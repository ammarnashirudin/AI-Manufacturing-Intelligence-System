
import pandas as pd
import numpy as np

from pathlib import Path

from sklearn.model_selection import RepeatedKFold, cross_validate
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

# ==========================================
# 1. PATH DAN DATA
# ==========================================

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "model_comparison"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_DIR / "daily_productivity.csv")

df = df.dropna(
    subset=[
        "production_kg",
        "shift_count",
        "operator_man_shifts"
    ]
).copy()

features = ["shift_count", "operator_man_shifts"]
target = "production_kg"

X = df[features]
y = df[target]

print("=" * 65)
print("MACHINE LEARNING MODEL COMPARISON")
print("=" * 65)

print("\nTotal observations:", len(df))
print("Features:", features)
print("Target:", target)

# ==========================================
# 2. CROSS VALIDATION
# ==========================================

cv = RepeatedKFold(
    n_splits=5,
    n_repeats=10,
    random_state=42
)

# ==========================================
# 3. DEFINISI MODEL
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
        random_state=42,
        n_jobs=-1
    )
}

scoring = {
    "MAE": "neg_mean_absolute_error",
    "RMSE": "neg_root_mean_squared_error",
    "R2": "r2"
}

# ==========================================
# 4. EVALUASI SEMUA MODEL
# ==========================================

all_results = []

for model_name, model in models.items():

    print(f"\nEvaluating: {model_name}")

    scores = cross_validate(
        model,
        X,
        y,
        cv=cv,
        scoring=scoring,
        n_jobs=-1
    )

    for i in range(len(scores["test_MAE"])):

        all_results.append({
            "model": model_name,
            "fold": i + 1,
            "MAE": -scores["test_MAE"][i],
            "RMSE": -scores["test_RMSE"][i],
            "R2": scores["test_R2"][i]
        })

# ==========================================
# 5. HASIL VALIDASI
# ==========================================

results = pd.DataFrame(all_results)

print("\n[1] MODEL COMPARISON RESULTS")

summary = (
    results.groupby("model")[["MAE", "RMSE", "R2"]]
    .agg(["mean", "std"])
)

print(summary.round(3).to_string())

# ==========================================
# 6. RANKING MODEL
# ==========================================

ranking = (
    results.groupby("model")
    .agg(
        MAE_mean=("MAE", "mean"),
        RMSE_mean=("RMSE", "mean"),
        R2_mean=("R2", "mean"),
        R2_std=("R2", "std")
    )
    .sort_values("MAE_mean")
    .reset_index()
)

ranking.insert(
    0,
    "rank",
    range(1, len(ranking) + 1)
)

print("\n[2] MODEL RANKING")
print(ranking.round(3).to_string(index=False))

# ==========================================
# 7. SIMPAN HASIL
# ==========================================

results.to_csv(
    OUTPUT_DIR / "all_model_cv_results.csv",
    index=False
)

summary.to_csv(
    OUTPUT_DIR / "model_comparison_summary.csv"
)

ranking.to_csv(
    OUTPUT_DIR / "model_ranking.csv",
    index=False
)

print("\n" + "=" * 65)
print("MODEL COMPARISON COMPLETED")
print("=" * 65)

print("\nOutput directory:")
print(OUTPUT_DIR)
