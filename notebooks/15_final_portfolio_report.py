import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "outputs" / "final_report"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load analysis outputs
productivity = pd.read_csv(
    ROOT / "outputs" / "productivity_intelligence" / "productivity_summary.csv"
)

decision = pd.read_csv(
    ROOT / "outputs" / "manufacturing_decision" / "decision_summary.csv"
)

period_validation = pd.read_csv(
    ROOT / "outputs" / "period_validation" / "period_validation_results.csv"
)

model_ranking = pd.read_csv(
    ROOT / "outputs" / "model_comparison" / "model_ranking.csv"
)

consistency = pd.read_csv(
    ROOT / "outputs" / "data_validation" / "productivity_consistency.csv"
)

daily_data = pd.read_csv(ROOT / "data" / "processed" / "daily_productivity.csv")
energy_data = pd.read_csv(ROOT / "data" / "processed" / "motor_energy_before.csv")

# Helper functions
def get_row(data, column, value):
    result = data[data[column].astype(str).str.lower() == value.lower()]
    if result.empty:
        raise ValueError(f"Data '{value}' tidak ditemukan pada kolom '{column}'.")
    return result.iloc[0]

def fmt(value, digits=2):
    return f"{value:,.{digits}f}"

before = get_row(decision, "period", "before")
after = get_row(decision, "period", "after")

before_prod = float(before["total_production_kg"])
after_prod = float(after["total_production_kg"])

before_man = float(before["total_man_shifts"])
after_man = float(after["total_man_shifts"])

before_weighted = float(before["weighted_productivity"])
after_weighted = float(after["weighted_productivity"])

def percentage_change(old, new):
    if old == 0:
        return 0
    return ((new - old) / old) * 100

productivity_change = percentage_change(before_weighted, after_weighted)
production_change = percentage_change(before_prod, after_prod)
man_shift_change = percentage_change(before_man, after_man)

# Data consistency
consistent_count = int(consistency["is_consistent"].astype(str).str.lower().eq("true").sum())
inconsistent_count = len(consistency) - consistent_count

# Best model based on cross-validation ranking
best_model = model_ranking.sort_values("rank").iloc[0]

# Best model in each cross-period validation direction
best_before_after = (
    period_validation[period_validation["training_period"] == "before"]
    .sort_values("MAE")
    .iloc[0]
)

best_after_before = (
    period_validation[period_validation["training_period"] == "after"]
    .sort_values("MAE")
    .iloc[0]
)

# Dataset counts
productivity_counts = daily_data["period"].str.lower().value_counts()
energy_counts = energy_data["condition"].str.lower().value_counts()

before_count = int(productivity_counts.get("before", 0))
after_count = int(productivity_counts.get("after", 0))

energy_before_count = int(energy_counts.get("before", 0))
energy_after_count = int(energy_counts.get("after", 0))

# Build report
lines = [
    "# AI Manufacturing Intelligence System",
    "",
    "## Final Portfolio Report",
    "",
    "### 1. Project Overview",
    "",
    "This project demonstrates a data-driven manufacturing intelligence workflow "
    "using Python and machine learning to analyze simulated tawas powder production data.",
    "",
    "The project covers exploratory data analysis, feature analysis, regression modelling, "
    "model validation, productivity intelligence, manufacturing decision support, "
    "and dashboard generation.",
    "",
    "### 2. Dataset Overview",
    "",
    "| Dataset | Observations |",
    "|---|---:|",
    f"| Daily productivity - Before | {before_count} |",
    f"| Daily productivity - After | {after_count} |",
    f"| Motor energy - Before | {energy_before_count} |",
    f"| Motor energy - After | {energy_after_count} |",
    f"| Total productivity observations | {len(daily_data)} |",
    f"| Total energy observations | {len(energy_data)} |",
    "",
    "### 3. Productivity Analysis",
    "",
    "| Indicator | Before | After |",
    "|---|---:|---:|",
    f"| Total production (kg) | {fmt(before_prod)} | {fmt(after_prod)} |",
    f"| Total man-shifts | {fmt(before_man, 0)} | {fmt(after_man, 0)} |",
    f"| Observations | {int(before['observation_count'])} | {int(after['observation_count'])} |",
    f"| Mean productivity (kg/man-shift) | {fmt(float(before['mean_productivity']))} | {fmt(float(after['mean_productivity']))} |",
    f"| Weighted productivity (kg/man-shift) | {fmt(before_weighted)} | {fmt(after_weighted)} |",
    f"| Productivity CV (%) | {fmt(float(before['productivity_cv_percent']))}% | {fmt(float(after['productivity_cv_percent']))}% |",
    "",
    "#### Changes between periods",
    "",
    f"- Weighted productivity change: **{productivity_change:+.2f}%**",
    f"- Total production change: **{production_change:+.2f}%**",
    f"- Total man-shifts change: **{man_shift_change:+.2f}%**",
    "",
    "Weighted productivity is calculated as total production divided by total man-shifts. "
    "It is not the same as the unweighted average of individual productivity observations.",
    "",
    "### 4. Data Quality and Consistency",
    "",
    f"- Total observations checked: {len(consistency)}",
    f"- Consistent observations: {consistent_count}",
    f"- Inconsistent observations: {inconsistent_count}",
    "",
    "Productivity consistency was checked by comparing recorded productivity against "
    "production divided by operator man-shifts, using a numerical tolerance.",
    "",
    "### 5. Machine Learning Model Comparison",
    "",
    f"Best model based on the model ranking: **{best_model['model']}**",
    "",
    "| Rank | Model | MAE | RMSE | R-squared |",
    "|---:|---|---:|---:|---:|",
]

for _, row in model_ranking.sort_values("rank").iterrows():
    lines.append(
        f"| {int(row['rank'])} | {row['model']} | "
        f"{fmt(float(row['MAE_mean']))} | "
        f"{fmt(float(row['RMSE_mean']))} | "
        f"{float(row['R2_mean']):.4f} |"
    )

lines.extend([
    "",
    "The model ranking is based on repeated cross-validation results. "
    "MAE and RMSE measure prediction error, while R-squared describes the proportion "
    "of target variation explained by the model under the evaluation setup.",
    "",
    "### 6. Cross-Period Model Validation",
    "",
    "| Training period | Testing period | Best model by MAE | MAE | RMSE | R-squared |",
    "|---|---|---|---:|---:|---:|",
    f"| Before | After | {best_before_after['model']} | {fmt(float(best_before_after['MAE']))} | {fmt(float(best_before_after['RMSE']))} | {float(best_before_after['R2']):.4f} |",
    f"| After | Before | {best_after_before['model']} | {fmt(float(best_after_before['MAE']))} | {fmt(float(best_after_before['RMSE']))} | {float(best_after_before['R2']):.4f} |",
    "",
    "Cross-period validation evaluates whether a model trained on one period "
    "can predict observations from the other period. Results may differ from "
    "random or repeated cross-validation because the data distributions can differ.",
    "",
    "### 7. Manufacturing Decision Insights",
    "",
    f"- The simulated After period has a weighted productivity change of {productivity_change:+.2f}% compared with Before.",
    f"- Total production changes by {production_change:+.2f}%.",
    f"- Total man-shifts change by {man_shift_change:+.2f}%.",
    f"- Productivity consistency checks found {inconsistent_count} inconsistent observations.",
    "",
    "These comparisons describe the generated dataset only. They do not establish "
    "that a real operational intervention caused the observed differences.",
    "",
    "### 8. Limitations",
    "",
    "- The datasets are synthetic and were generated for demonstration purposes.",
    "- The sample size is limited and does not represent a verified industrial production history.",
    "- The model results may reflect relationships built into the synthetic data generator.",
    "- Correlation and regression results should not be interpreted as proof of causation.",
    "- Energy cost assumptions are illustrative and must not be treated as a verified electricity tariff.",
    "- Further validation with real, sufficiently large, and representative plant data is required.",
    "",
    "### 9. Conclusion",
    "",
    "This project demonstrates an end-to-end manufacturing analytics and machine learning "
    "workflow, from data preparation and validation to predictive modelling and decision support. "
    "The results show how production and workforce indicators can be organized into measurable "
    "insights and model evaluation outputs.",
    "",
    "The current implementation is a portfolio proof-of-concept, not a production-ready "
    "industrial decision system. Real operational data and domain validation are required "
    "before using its outputs for manufacturing decisions.",
    "",
    "---",
    "",
    "*Generated automatically from the latest project output CSV files.*",
])

report = "\n".join(lines)

report_path = OUTPUT_DIR / "portfolio_report.md"
report_path.write_text(report, encoding="utf-8")

print("=" * 60)
print("FINAL PORTFOLIO REPORT")
print("=" * 60)
print(f"Report saved: {report_path}")
print(f"Productivity observations: {len(daily_data)}")
print(f"Energy observations: {len(energy_data)}")
print(f"Consistency: {consistent_count}/{len(consistency)}")
print(f"Best CV model: {best_model['model']}")
print("Status: SUCCESS")
