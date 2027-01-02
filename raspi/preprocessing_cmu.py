# ==========================================================
# PROJECT: KEYSTROKE DYNAMICS - DATASET CMU
# BAGIAN: PREPROCESSING DAN PEMBAGIAN DATASET
# ==========================================================

from pathlib import Path
import pandas as pd

# ----------------------------------------------------------
# 1. MENENTUKAN LOKASI PROJECT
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
print("PREPROCESSING DATASET CMU")
print("=" * 55)

print("\nDataset berhasil dibaca!")
print("Jumlah data awal:", len(df))

# ----------------------------------------------------------
# 3. MEMISAHKAN METADATA DAN FITUR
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

print("\nJumlah fitur:", len(feature_columns))

# Memastikan jumlah fitur sesuai ketentuan
assert len(feature_columns) == 31

# ----------------------------------------------------------
# 4. MEMBAGI DATA TRAINING DAN TESTING
# ----------------------------------------------------------

# Sesi 1-4 untuk training
train_df = df[
    df["sessionIndex"].between(1, 4)
].copy()

# Sesi 5-8 untuk testing
test_df = df[
    df["sessionIndex"].between(5, 8)
].copy()

# ----------------------------------------------------------
# 5. MEMISAHKAN FITUR (X) DAN LABEL (y)
# ----------------------------------------------------------

X_train = train_df[feature_columns]
y_train = train_df["subject"]

X_test = test_df[feature_columns]
y_test = test_df["subject"]

# ----------------------------------------------------------
# 6. MEMASTIKAN PEMBAGIAN DATA BENAR
# ----------------------------------------------------------

assert len(X_train) == 10200
assert len(X_test) == 10200

assert X_train.shape[1] == 31
assert X_test.shape[1] == 31

assert set(y_train.unique()) == set(y_test.unique())

assert set(train_df["sessionIndex"]).isdisjoint(
    set(test_df["sessionIndex"])
)

# ----------------------------------------------------------
# 7. MENYIMPAN DATA TRAINING DAN TESTING
# ----------------------------------------------------------

train_output = pd.concat(
    [y_train.rename("subject"), X_train],
    axis=1
)

test_output = pd.concat(
    [y_test.rename("subject"), X_test],
    axis=1
)

train_output.to_csv(
    RESULT_DIR / "train_cmu.csv",
    index=False
)

test_output.to_csv(
    RESULT_DIR / "test_cmu.csv",
    index=False
)

# ----------------------------------------------------------
# 8. MENAMPILKAN HASIL PREPROCESSING
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("HASIL PEMBAGIAN DATA")
print("=" * 55)

print("\nDATA TRAINING")
print("Sesi             : 1 - 4")
print("Jumlah sampel    :", len(X_train))
print("Jumlah fitur     :", X_train.shape[1])
print("Jumlah subjek    :", y_train.nunique())

print("\nDATA TESTING")
print("Sesi             : 5 - 8")
print("Jumlah sampel    :", len(X_test))
print("Jumlah fitur     :", X_test.shape[1])
print("Jumlah subjek    :", y_test.nunique())

print("\n" + "=" * 55)
print("FILE BERHASIL DISIMPAN")
print("=" * 55)

print("Training : Results/train_cmu.csv")
print("Testing  : Results/test_cmu.csv")

print("\nPREPROCESSING BERHASIL!")