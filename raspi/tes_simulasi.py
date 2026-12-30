# Data buatan, bukan untuk laporan
import tempfile
from pathlib import Path

import numpy as np

import model_kelas as mk
from features import KODE, NAMA_FITUR, ekstrak_fitur

rng = np.random.default_rng(1)
TIM_B = [f"b0{i}" for i in range(1, 7)]
gaya = {o: (rng.uniform(70, 130, 11), rng.uniform(120, 300, 11))
        for o in TIM_B + ["a01", "a02"]}


def ketikan(orang, mode, akun=None):
    hold, jeda = gaya[orang]
    t, tombol = 1000.0, []
    for i, kode in enumerate(KODE):
        h = max(20, rng.normal(hold[i], 12))
        tombol.append({"code": kode, "down": t, "up": t + h})
        t += max(30, rng.normal(jeda[i], 35))
    return {"pengetik": orang, "mode": mode, "akun": akun, "tombol": tombol}


# Tes fitur
tombol = [{"code": k, "down": i * 100, "up": i * 100 + 80}
          for i, k in enumerate(KODE)]
tombol[1]["up"] = 230
f = dict(zip(NAMA_FITUR, ekstrak_fitur({"tombol": tombol})))
assert len(f) == 31
assert abs(f["H.period"] - 0.08) < 1e-9
assert abs(f["DD.period.t"] - 0.10) < 1e-9
assert abs(f["UD.period.t"] - 0.02) < 1e-9
assert abs(f["UD.t.i"] + 0.03) < 1e-9

# Tes ketikan salah
try:
    ekstrak_fitur({"tombol": tombol[:-1]})
    raise SystemExit("GAGAL")
except ValueError:
    pass

# Tes alur penuh
with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    for o in TIM_B:
        for _ in range(30):
            mk.simpan_daftar(ketikan(o, "daftar"), d / "daftar")
    model = mk.latih(d / "daftar", d / "model.joblib")

    rencana = [(o, o) for o in TIM_B for _ in range(10)]
    rencana += [(o, a) for o in TIM_B for a in TIM_B if a != o
                for _ in range(5)]
    rencana += [(o, "b01") for o in ("a01", "a02") for _ in range(5)]
    for o, a in rencana:
        data = ketikan(o, "uji", a)
        mk.simpan_uji(data, mk.prediksi(model, data), d / "uji.csv")

    hasil = mk.evaluasi(model, d / "uji.csv")
    assert hasil["jumlah_uji"] == 220
    print(hasil)
print("Semua tes lolos")
