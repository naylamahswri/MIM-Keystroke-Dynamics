import csv
import json
import re
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, f1_score

from features import NAMA_FITUR, ekstrak_fitur

FOLDER_DAFTAR = Path("daftar")
FILE_MODEL = Path("model_ketik.joblib")
FILE_UJI = Path("uji.csv")


def cek_id(id_samaran):
    if not re.fullmatch(r"[ab]\d{2}", str(id_samaran)):
        raise ValueError("ID tidak valid")
    return id_samaran


def tambah_baris(file, kolom, baris):
    file = Path(file)
    file.parent.mkdir(parents=True, exist_ok=True)
    baru = not file.exists()
    with file.open("a", newline="") as f:
        w = csv.writer(f)
        if baru:
            w.writerow(kolom)
        w.writerow(baris)


def simpan_daftar(data, folder=FOLDER_DAFTAR):
    file = Path(folder) / f"{cek_id(data['pengetik'])}.csv"
    tambah_baris(file, NAMA_FITUR, ekstrak_fitur(data))


def latih(folder=FOLDER_DAFTAR, file_model=FILE_MODEL):
    bagian = []
    for file in sorted(Path(folder).glob("*.csv")):
        df = pd.read_csv(file)
        df["pengetik"] = file.stem
        bagian.append(df)
    if len(bagian) < 2:
        raise ValueError("Butuh data minimal 2 orang")
    semua = pd.concat(bagian)
    model = RandomForestClassifier(n_estimators=300, random_state=42)
    model.fit(semua[NAMA_FITUR], semua["pengetik"])
    joblib.dump(model, file_model)
    return model


def prediksi(model, data):
    akun = cek_id(data["akun"])
    X = pd.DataFrame([ekstrak_fitur(data)], columns=NAMA_FITUR)
    peluang = model.predict_proba(X)[0]
    i = peluang.argmax()
    tebakan = str(model.classes_[i])
    return {
        "pengetik": cek_id(data["pengetik"]),
        "akun": akun,
        "tebakan": tebakan,
        "keyakinan": round(float(peluang[i]), 3),
        "diterima": tebakan == akun,
    }


def simpan_uji(data, hasil, file=FILE_UJI):
    tambah_baris(file, list(hasil) + NAMA_FITUR,
                 list(hasil.values()) + ekstrak_fitur(data))


def persen(nilai):
    return round(float(nilai.mean()) * 100, 1) if len(nilai) else None


def evaluasi(model, file=FILE_UJI):
    df = pd.read_csv(file)
    kelas = [str(k) for k in model.classes_]
    luar = ~df.pengetik.isin(kelas)
    pemilik = df.pengetik == df.akun
    kenal = df[~luar]
    f1 = f1_score(kenal.pengetik, kenal.tebakan, labels=kelas,
                  average="macro", zero_division=0)
    cm = confusion_matrix(kenal.pengetik, kenal.tebakan, labels=kelas)
    return {
        "jumlah_uji": len(df),
        "akurasi": persen(kenal.pengetik == kenal.tebakan),
        "f1_macro": round(float(f1) * 100, 1),
        "FAR": persen(df.diterima[~pemilik]),
        "FAR_teman": persen(df.diterima[~pemilik & ~luar]),
        "FAR_luar": persen(df.diterima[luar]),
        "FRR": persen(~df.diterima[pemilik]),
        "kelas": kelas,
        "confusion_matrix": cm.tolist(),
    }


if __name__ == "__main__":
    model = latih()
    if FILE_UJI.exists():
        print(json.dumps(evaluasi(model), indent=2))
