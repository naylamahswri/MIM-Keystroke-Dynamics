# ==========================================================
# PROJECT: KEYSTROKE DYNAMICS - DATASET CMU
# BAGIAN: MEMBACA DAN MEMERIKSA DATASET
# ==========================================================

from pathlib import Path
import pandas as pd

# 1. Menentukan lokasi folder project
PROJECT_DIR = Path(__file__).resolve().parent.parent

# 2. Menentukan lokasi dataset
DATASET_PATH = (
    PROJECT_DIR
    / "Dataset"
    / "DSL-StrongPasswordData.csv"
)

# 3. Memeriksa keberadaan dataset
if not DATASET_PATH.exists():
    raise FileNotFoundError(
        f"Dataset tidak ditemukan: {DATASET_PATH}"
    )

# 4. Membaca dataset CMU
df = pd.read_csv(DATASET_PATH)

# 5. Menampilkan ukuran dataset
print("=" * 55)
print("INFORMASI DATASET CMU")
print("=" * 55)

print(f"Jumlah baris data  : {df.shape[0]}")
print(f"Jumlah kolom       : {df.shape[1]}")

# 6. Memeriksa jumlah subjek
print("\nJUMLAH SUBJEK")
print("-" * 55)

print("Jumlah orang:", df["subject"].nunique())

# 7. Memeriksa jumlah sesi
print("\nINFORMASI SESI")
print("-" * 55)

print("Sesi yang tersedia:",
      sorted(df["sessionIndex"].unique()))

# 8. Memisahkan kolom identitas dan fitur
metadata = [
    "subject",
    "sessionIndex",
    "rep"
]

feature_columns = [
    col for col in df.columns
    if col not in metadata
]

print("\nINFORMASI FITUR")
print("-" * 55)

print("Jumlah fitur:", len(feature_columns))

# 9. Memeriksa data kosong
print("\nPEMERIKSAAN DATA KOSONG")
print("-" * 55)

print("Total data kosong:",
      df.isnull().sum().sum())

# 10. Menampilkan lima data pertama
print("\nLIMA DATA PERTAMA")
print("-" * 55)

print(df.head().to_string(index=False))

# 11. Memeriksa distribusi data setiap subjek
print("\nJUMLAH DATA PER SUBJEK")
print("-" * 55)

print(df["subject"].value_counts().head())

print("\n" + "=" * 55)
print("PEMERIKSAAN DATASET SELESAI")
print("=" * 55)