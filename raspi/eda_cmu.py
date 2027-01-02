# ==========================================================
# PROJECT: KEYSTROKE DYNAMICS - CMU DATASET
# BAGIAN: EXPLORATORY DATA ANALYSIS (EDA)
# ==========================================================

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------------------------------------
# 1. MENENTUKAN LOKASI FILE
# ----------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = (
    PROJECT_DIR
    / "Dataset"
    / "DSL-StrongPasswordData.csv"
)

RESULT_DIR = PROJECT_DIR / "Results"
RESULT_DIR.mkdir(exist_ok=True)

# ----------------------------------------------------------
# 2. MEMBACA DATASET
# ----------------------------------------------------------

df = pd.read_csv(DATASET_PATH)

print("=" * 55)
print("EXPLORATORY DATA ANALYSIS - CMU DATASET")
print("=" * 55)

# ----------------------------------------------------------
# 3. ANALISIS JUMLAH DATA SETIAP SUBJEK
# ----------------------------------------------------------

subject_counts = df["subject"].value_counts().sort_index()

print("\nJumlah data setiap subjek:")
print(subject_counts)

print("\nStatistik jumlah data setiap subjek:")
print(subject_counts.describe())

# Visualisasi
plt.figure(figsize=(14, 5))

subject_counts.plot(kind="bar")

plt.title("Jumlah Sampel Ketikan Setiap Subjek")
plt.xlabel("Subject")
plt.ylabel("Jumlah Sampel")
plt.tight_layout()

plt.savefig(
    RESULT_DIR / "01_jumlah_subjek.png",
    dpi=300
)

plt.close()

# ----------------------------------------------------------
# 4. ANALISIS JUMLAH DATA SETIAP SESI
# ----------------------------------------------------------

session_counts = (
    df["sessionIndex"]
    .value_counts()
    .sort_index()
)

print("\nJumlah data setiap sesi:")
print(session_counts)

plt.figure(figsize=(8, 5))

session_counts.plot(kind="bar")

plt.title("Distribusi Sampel Berdasarkan Sesi")
plt.xlabel("Session")
plt.ylabel("Jumlah Sampel")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    RESULT_DIR / "02_jumlah_sesi.png",
    dpi=300
)

plt.close()

# ----------------------------------------------------------
# 5. STATISTIK DESKRIPTIF 31 FITUR
# ----------------------------------------------------------

metadata = [
    "subject",
    "sessionIndex",
    "rep"
]

feature_columns = [
    col for col in df.columns
    if col not in metadata
]

statistics = df[feature_columns].describe().T

statistics.to_csv(
    RESULT_DIR / "03_statistik_fitur.csv"
)

print("\nStatistik deskriptif fitur:")
print(statistics)

# ----------------------------------------------------------
# 6. DISTRIBUSI FITUR HOLD TIME, DD, DAN UD
# ----------------------------------------------------------

selected_features = [
    "H.period",
    "DD.period.t",
    "UD.period.t"
]

for feature in selected_features:

    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x=feature,
        bins=40,
        kde=True
    )

    plt.title(f"Distribusi Fitur {feature}")
    plt.xlabel("Nilai Waktu (detik)")
    plt.ylabel("Frekuensi")

    plt.tight_layout()

    filename = feature.replace(".", "_")

    plt.savefig(
        RESULT_DIR / f"04_distribusi_{filename}.png",
        dpi=300
    )

    plt.close()

# ----------------------------------------------------------
# 7. MENAMPILKAN HASIL AKHIR
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("EDA SELESAI")
print("=" * 55)

print("\nSeluruh hasil tersimpan di folder Results.")