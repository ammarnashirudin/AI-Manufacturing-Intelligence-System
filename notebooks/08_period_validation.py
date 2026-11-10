
import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ==========================================
# 1. PATH DAN DATA
# ==========================================

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "period_validation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_DIR / "daily_productivity.csv")

df = df.dropna(
    subset=[
        "period",
        "production_kg",
        "shift_count",
        "operator_man_shifts"
    ]
).copy()

features = ["shift_count", "operator_man_shifts"]
target = "production_kg"

# ==========================================
# 2. DEFINISI MODEL
# ==========================================

models = {
    "Dummy Regressor": DummyRegressor(strategy="mean"),

    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        max_depth=2,
        min_samples_leaf=3,
        random_state=42
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        max_depth=3,
        min_samples_leaf=3,
        random_state=42
    )
}

# ==========================================
# 3. VALIDASI ANTAR PERIODE
# ==========================================

period_splits = [
    ("before", "after"),
    ("after", "before")
]

all_results = []
all_predictions = []

print("=" * 65)
print("BEFORE VS AFTER MODEL VALIDATION")
print("=" * 65)

for train_period, test_period in period_splits:

    train_df = df[df["period"] == train_period]
    test_df = df[df["period"] == test_period]

    X_train = train_df[features]
    y_train = train_df[target]

    X_test = test_df[features]
    y_test = test_df[target]

    print(f"\nTraining: {train_period.upper()}")
    print(f"Testing : {test_period.upper()}")
    print("Training rows:", len(train_df))
    print("Testing rows:", len(test_df))

    for model_name, model in models.items():

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        mae = mean_absolute_error(y_test, predictions)
        rmse = np.sqrt(mean_squared_error(y_test, predictions))
        r2 = r2_score(y_test, predictions)

        all_results.append({
            "training_period": train_period,
            "testing_period": test_period,
            "model": model_name,
            "MAE": mae,
            "RMSE": rmse,
            "R2": r2
        })

        for actual, predicted in zip(y_test, predictions):

            all_predictions.append({
                "training_period": train_period,
                "testing_period": test_period,
                "model": model_name,
                "actual_production_kg": actual,
                "predicted_production_kg": predicted,
                "error_kg": actual - predicted
            })

        print(
            f"{model_name:20s} | "
            f"MAE: {mae:9.2f} | "
            f"RMSE: {rmse:9.2f} | "
            f"R2: {r2:7.3f}"
        )

# ==========================================
# 4. HASIL DAN PENYIMPANAN
# ==========================================

results = pd.DataFrame(all_results)
predictions_df = pd.DataFrame(all_predictions)

print("\n[1] FINAL COMPARISON")
print(results.round(3).to_string(index=False))

results.to_csv(
    OUTPUT_DIR / "period_validation_results.csv",
    index=False
)

predictions_df.to_csv(
    OUTPUT_DIR / "period_validation_predictions.csv",
    index=False
)

print("\n" + "=" * 65)
print("PERIOD VALIDATION COMPLETED")
print("=" * 65)

print("\nOutput directory:")
print(OUTPUT_DIR)
