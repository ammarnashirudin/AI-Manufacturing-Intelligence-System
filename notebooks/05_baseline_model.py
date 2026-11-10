
import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ==========================================
# 1. PATH DAN DATA
# ==========================================

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "baseline_model"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_DIR / "daily_productivity.csv")
df = df.dropna(subset=[
    "production_kg",
    "shift_count",
    "operator_man_shifts"
]).copy()

# ==========================================
# 2. MENENTUKAN FITUR DAN TARGET
# ==========================================

features = ["shift_count", "operator_man_shifts"]
target = "production_kg"

X = df[features]
y = df[target]

print("=" * 60)
print("BASELINE MACHINE LEARNING")
print("=" * 60)

print("\nJumlah data:", len(df))
print("Fitur:", features)
print("Target:", target)

# ==========================================
# 3. MEMBAGI DATA
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nJumlah data training:", len(X_train))
print("Jumlah data testing:", len(X_test))

# ==========================================
# 4. LINEAR REGRESSION
# ==========================================

model = LinearRegression()
model.fit(X_train, y_train)

prediction = model.predict(X_test)

# ==========================================
# 5. DUMMY BASELINE
# ==========================================

dummy = DummyRegressor(strategy="mean")
dummy.fit(X_train, y_train)

dummy_prediction = dummy.predict(X_test)

# ==========================================
# 6. EVALUASI MODEL
# ==========================================

def evaluate_model(actual, predicted, model_name):
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    r2 = r2_score(actual, predicted)

    return {
        "model": model_name,
        "MAE": mae,
        "RMSE": rmse,
        "R2": r2
    }

results = pd.DataFrame([
    evaluate_model(y_test, prediction, "Linear Regression"),
    evaluate_model(y_test, dummy_prediction, "Dummy Regressor")
])

print("\n[1] MODEL EVALUATION")
print(results.round(3).to_string(index=False))

# ==========================================
# 7. KOEFISIEN MODEL
# ==========================================

print("\n[2] MODEL COEFFICIENTS")

for feature, coefficient in zip(features, model.coef_):
    print(f"{feature}: {coefficient:.3f}")

print("Intercept:", round(model.intercept_, 3))

# ==========================================
# 8. HASIL PREDIKSI
# ==========================================

prediction_result = pd.DataFrame({
    "actual_production_kg": y_test.values,
    "predicted_production_kg": prediction,
    "error_kg": y_test.values - prediction
})

print("\n[3] PREDICTION COMPARISON")
print(prediction_result.round(2).to_string(index=False))

# ==========================================
# 9. SIMPAN HASIL
# ==========================================

results.to_csv(
    OUTPUT_DIR / "model_evaluation.csv",
    index=False
)

prediction_result.to_csv(
    OUTPUT_DIR / "prediction_results.csv",
    index=False
)

print("\n" + "=" * 60)
print("BASELINE MODEL COMPLETED")
print("=" * 60)
print("Output directory:")
print(OUTPUT_DIR)
