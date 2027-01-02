from pathlib import Path
import pandas as pd
import joblib

# Lokasi project
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Lokasi model
MODEL_PATH = PROJECT_DIR / "Models" / "model_cmu_validation.joblib"

# Lokasi data testing
TEST_PATH = PROJECT_DIR / "Results" / "test_cmu.csv"

# Membuka model
model = joblib.load(MODEL_PATH)

# Membaca data testing
df = pd.read_csv(TEST_PATH)

# Memisahkan fitur dan label
X_test = df.drop(columns=["subject"])
y_test = df["subject"].astype(str)

# Memeriksa kesesuaian fitur
assert list(X_test.columns) == list(model.feature_names_in_)

# Melakukan prediksi ulang
prediksi = model.predict(X_test)

# Menghitung akurasi
accuracy = (prediksi == y_test).mean()

print("=" * 50)
print("PEMERIKSAAN MODEL RANDOM FOREST")
print("=" * 50)

print("Model berhasil dibuka!")
print("Jumlah pohon:", len(model.estimators_))
print("Jumlah fitur:", model.n_features_in_)
print("Jumlah kelas:", len(model.classes_))
print("Jumlah data uji:", len(X_test))

print("\nAkurasi prediksi ulang:", round(accuracy, 4))

print("\nContoh hasil prediksi:")

for i in range(5):
    print(
        f"Data {i+1}: "
        f"Asli = {y_test.iloc[i]}, "
        f"Prediksi = {prediksi[i]}"
    )

print("\nMODEL BERHASIL DIPERIKSA!")