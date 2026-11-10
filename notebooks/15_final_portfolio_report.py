from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "outputs" / "final_report"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

report = r"""
# AI Manufacturing Intelligence System
## Tawas Powder Production Analysis

### 1. Project Overview

This project develops an exploratory AI Manufacturing Intelligence
System to analyze tawas powder production performance.

The system combines:
- Data understanding and cleaning
- Exploratory data analysis
- Correlation and outlier analysis
- Feature selection
- Machine learning model comparison
- Cross-period model validation
- Productivity intelligence
- Manufacturing decision support
- Data visualization

### 2. Project Objectives

1. Analyze production performance before and after process changes.
2. Evaluate labor productivity.
3. Identify patterns in production and manpower data.
4. Explore machine learning models for production estimation.
5. Generate data-driven operational insights.

### 3. Dataset Overview

Productivity dataset:
- 50 valid observations
- 26 Before observations
- 24 After observations

Energy dataset:
- 4 actual observations
- All available readings belong to Before period

Important:
The energy dataset is too small for reliable predictive modeling.

### 4. Productivity Analysis

| KPI | Before | After |
|---|---:|---:|
| Total production | 135,750 kg | 99,350 kg |
| Total man-shifts | 63 | 24 |
| Weighted productivity | 2,154.76 | 4,139.58 kg/man-shift |

Key findings:
- Weighted labor productivity increased by 92.11%.
- Total production decreased by 26.81%.
- Total man-shifts decreased by 61.90%.

The results indicate higher recorded labor productivity in the
After period, while total output was lower.

### 5. Machine Learning Results

Repeated 5-fold cross-validation, repeated 10 times:

| Model | MAE (kg) | RMSE (kg) | Mean R2 |
|---|---:|---:|---:|
| Linear Regression | 570.365 | 762.019 | 0.578 |
| Decision Tree | 595.147 | 790.024 | 0.561 |
| Random Forest | 686.276 | 960.394 | 0.486 |
| Dummy Regressor | 965.265 | 1593.172 | -0.216 |

Linear Regression performed best on average among the tested models.

However, model performance varied considerably across folds.
Therefore, this model is an exploratory baseline and is not yet
recommended for operational production decisions.

### 6. Cross-Period Validation

Training on Before and testing on After:
- Decision Tree MAE: 543.75 kg
- Random Forest MAE: 511.38 kg
- Linear Regression MAE: 2,639.58 kg

Training on After and testing on Before:
- Model errors were substantially higher.
- The After dataset has only one observed feature combination:
  shift_count = 1 and operator_man_shifts = 1.

This indicates limited generalization across production periods.

### 7. Manufacturing Intelligence

Main operational insights:

1. Labor productivity improved in the After period.
2. Total production decreased.
3. Labor input decreased substantially.
4. Relative productivity variation increased:
   Before CV = 12.46%
   After CV = 17.60%.
5. Further operational monitoring is needed to understand
   productivity variation.

### 8. Data Quality Limitations

- The original workbook summary differs from the daily productivity
  records.
- Arithmetic consistency checks passed for 50 observations, but this
  does not prove the source records are operationally correct.
- Date labels do not contain validated years.
- Energy readings are available only for Before.
- Additional process variables such as downtime, operating hours,
  temperature, and feedstock quality are not available in the
  processed datasets.

The source workbook should be reconciled before using the findings
for official operational decisions.

### 9. Recommendations

1. Reconcile daily records with the original workbook summary.
2. Collect more production observations across different periods.
3. Record actual operating hours and downtime.
4. Record energy consumption for both Before and After.
5. Monitor product quality and raw material characteristics.
6. Validate models using future production data.
7. Avoid automatic operational decisions until the model is
   sufficiently validated.

### 10. Conclusion

The exploratory analysis shows that weighted labor productivity
increased by 92.11% in the After period, while total production
decreased by 26.81%.

Linear Regression achieved the best average cross-validation
performance among the tested models, but its performance was
unstable and cross-period generalization was weak.

The current system is best positioned as an exploratory
manufacturing decision-support prototype rather than a
production-ready predictive system.

### 11. Future Development

- Build an interactive dashboard.
- Integrate production data collection.
- Add energy efficiency monitoring.
- Include downtime and quality variables.
- Retrain and validate models using larger datasets.
- Integrate alerts and automated reporting.
"""

report_path = OUTPUT_DIR / "portfolio_report.md"

with open(report_path, "w", encoding="utf-8") as file:
    file.write(report.strip())

print("=" * 65)
print("AI MANUFACTURING INTELLIGENCE SYSTEM")
print("STAGE 15 - FINAL PORTFOLIO REPORT")
print("=" * 65)

print("\nReport successfully generated.")
print("File:", report_path)

print("\nReport sections:")
print("- Project Overview")
print("- Dataset Overview")
print("- Productivity Analysis")
print("- Machine Learning Results")
print("- Cross-Period Validation")
print("- Manufacturing Intelligence")
print("- Data Quality Limitations")
print("- Recommendations")
print("- Conclusion")
print("- Future Development")

print("\n" + "=" * 65)
print("STAGE 15 COMPLETED")
print("=" * 65)