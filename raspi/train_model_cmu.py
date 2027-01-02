# ==========================================================
# PROJECT: KEYSTROKE DYNAMICS - CMU DATASET
# BAGIAN: TRAINING RANDOM FOREST
# ==========================================================

from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# ----------------------------------------------------------
# 1. MENENTUKAN LOKASI PROJECT
# ----------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

RESULT_DIR = PROJECT_DIR / "Results"
MODEL_DIR = PROJECT_DIR / "Models"

MODEL_DIR.mkdir(exist_ok=True)
RESULT_DIR.mkdir(exist_ok=True)

TRAIN_PATH = RESULT_DIR / "train_cmu.csv"
TEST_PATH = RESULT_DIR / "test_cmu.csv"

# ----------------------------------------------------------
# 2. MEMBACA DATA TRAINING DAN TESTING
# ----------------------------------------------------------

train_df = pd.read_csv(TRAIN_PATH)
test_df = pd.read_csv(TEST_PATH)

# Memisahkan fitur dan label
X_train = train_df.drop(columns=["subject"])
y_train = train_df["subject"].astype(str)

X_test = test_df.drop(columns=["subject"])
y_test = test_df["subject"].astype(str)

print("=" * 55)
print("TRAINING RANDOM FOREST - DATASET CMU")
print("=" * 55)

print("\nData Training :", X_train.shape)
print("Data Testing  :", X_test.shape)

# Memastikan fitur training dan testing sama
assert list(X_train.columns) == list(X_test.columns)
assert X_train.shape[1] == 31

# ----------------------------------------------------------
# 3. MEMBUAT MODEL RANDOM FOREST
# ----------------------------------------------------------

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    n_jobs=-1
)

# ----------------------------------------------------------
# 4. MELATIH MODEL
# ----------------------------------------------------------

print("\nMemulai training model...")

model.fit(X_train, y_train)

print("Training selesai!")

# ----------------------------------------------------------
# 5. MELAKUKAN PREDIKSI
# ----------------------------------------------------------

y_pred = model.predict(X_test)

print("\nPrediksi testing selesai!")

# ----------------------------------------------------------
# 6. MENGHITUNG METRIK EVALUASI
# ----------------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

f1_macro = f1_score(
    y_test,
    y_pred,
    average="macro"
)

f1_weighted = f1_score(
    y_test,
    y_pred,
    average="weighted"
)

print("\n" + "=" * 55)
print("HASIL EVALUASI MODEL")
print("=" * 55)

print(f"Accuracy    : {accuracy:.4f}")
print(f"F1 Macro    : {f1_macro:.4f}")
print(f"F1 Weighted : {f1_weighted:.4f}")

# ----------------------------------------------------------
# 7. MEMBUAT CONFUSION MATRIX
# ----------------------------------------------------------

labels = sorted(y_train.unique())

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

cm_df = pd.DataFrame(
    cm,
    index=labels,
    columns=labels
)

cm_df.to_csv(
    RESULT_DIR / "confusion_matrix_cmu.csv"
)

# Visualisasi confusion matrix
plt.figure(figsize=(18, 15))

sns.heatmap(
    cm,
    cmap="Blues",
    xticklabels=labels,
    yticklabels=labels,
    annot=False
)

plt.title("Confusion Matrix - Random Forest CMU")
plt.xlabel("Predicted Subject")
plt.ylabel("Actual Subject")

plt.tight_layout()

plt.savefig(
    RESULT_DIR / "confusion_matrix_cmu.png",
    dpi=300
)

plt.close()

# ----------------------------------------------------------
# 8. MEMBUAT CLASSIFICATION REPORT
# ----------------------------------------------------------

report = classification_report(
    y_test,
    y_pred,
    labels=labels,
    output_dict=True,
    zero_division=0
)

report_df = pd.DataFrame(report).transpose()

report_df.to_csv(
    RESULT_DIR / "classification_report_cmu.csv"
)

# ----------------------------------------------------------
# 9. MENYIMPAN MODEL RANDOM FOREST
# ----------------------------------------------------------

MODEL_PATH = MODEL_DIR / "model_cmu_validation.joblib"

joblib.dump(model, MODEL_PATH)

# ----------------------------------------------------------
# 10. MENYIMPAN HASIL EVALUASI KE JSON
# ----------------------------------------------------------

evaluation = {
    "model": "Random Forest",
    "n_estimators": 300,
    "random_state": 42,
    "jumlah_training": int(len(X_train)),
    "jumlah_testing": int(len(X_test)),
    "jumlah_fitur": int(X_train.shape[1]),
    "jumlah_subjek": int(y_train.nunique()),
    "accuracy": float(accuracy),
    "f1_macro": float(f1_macro),
    "f1_weighted": float(f1_weighted)
}

with open(
    RESULT_DIR / "validasi_ketik.json",
    "w"
) as file:
    json.dump(evaluation, file, indent=4)

# ----------------------------------------------------------
# 11. MENAMPILKAN HASIL AKHIR
# ----------------------------------------------------------

print("\n" + "=" * 55)
print("PROSES TRAINING SELESAI")
print("=" * 55)

print("\nModel tersimpan:")
print("Models/model_cmu_validation.joblib")

print("\nHasil evaluasi:")
print("Results/validasi_ketik.json")

print("\nConfusion matrix:")
print("Results/confusion_matrix_cmu.csv")
print("Results/confusion_matrix_cmu.png")

print("\nClassification report:")
print("Results/classification_report_cmu.csv")