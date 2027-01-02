from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Lokasi project
PROJECT_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_DIR / "Models" / "model_cmu_validation.joblib"
TEST_PATH = PROJECT_DIR / "Results" / "test_cmu.csv"
RESULT_DIR = PROJECT_DIR / "Results"

# Membaca model dan data testing
model = joblib.load(MODEL_PATH)
test_df = pd.read_csv(TEST_PATH)

X_test = test_df.drop(columns=["subject"])
y_test = test_df["subject"].astype(str)

# Memastikan urutan fitur sesuai model
X_test = X_test[model.feature_names_in_]

# Melakukan prediksi
y_pred = model.predict(X_test)

# Menghitung metrik
accuracy = accuracy_score(y_test, y_pred)
f1_macro = f1_score(y_test, y_pred, average="macro")
f1_weighted = f1_score(y_test, y_pred, average="weighted")

classes = model.classes_

# Confusion matrix
cm = confusion_matrix(
    y_test,
    y_pred,
    labels=classes
)

cm_df = pd.DataFrame(
    cm,
    index=classes,
    columns=classes
)

cm_df.to_csv(RESULT_DIR / "confusion_matrix_cmu.csv")

plt.figure(figsize=(18, 15))

sns.heatmap(
    cm,
    cmap="Blues",
    xticklabels=classes,
    yticklabels=classes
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

# Classification report
report = classification_report(
    y_test,
    y_pred,
    labels=classes,
    output_dict=True,
    zero_division=0
)

pd.DataFrame(report).transpose().to_csv(
    RESULT_DIR / "classification_report_cmu.csv"
)

# Hasil validasi
hasil = {
    "model": "Random Forest",
    "jumlah_data_testing": int(len(X_test)),
    "jumlah_fitur": int(X_test.shape[1]),
    "jumlah_subjek": int(len(classes)),
    "accuracy": float(accuracy),
    "f1_macro": float(f1_macro),
    "f1_weighted": float(f1_weighted)
}

with open(
    RESULT_DIR / "validasi_ketik.json",
    "w"
) as file:
    json.dump(hasil, file, indent=4)

# Menampilkan hasil
print("=" * 50)
print("HASIL VALIDASI RANDOM FOREST CMU")
print("=" * 50)

print("Jumlah data testing:", len(X_test))
print("Jumlah fitur:", X_test.shape[1])
print("Jumlah subjek:", len(classes))

print(f"\nAccuracy    : {accuracy:.4f}")
print(f"F1 Macro    : {f1_macro:.4f}")
print(f"F1 Weighted : {f1_weighted:.4f}")

print("\nHasil validasi berhasil disimpan!")
print("Model yang digunakan: model_cmu_validation.joblib")
print("Output: Results/validasi_ketik.json")

print("\nVALIDASI SELESAI!")