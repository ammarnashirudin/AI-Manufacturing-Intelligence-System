# AI Manufacturing Intelligence System

**Manufacturing Analytics, Machine Learning, and Decision Support using Python**

## Project Overview

AI Manufacturing Intelligence System is an end-to-end manufacturing analytics and machine learning portfolio project focused on fine tawas powder production.

The project demonstrates how Python and machine learning can support production performance analysis, workforce productivity monitoring, model evaluation, data quality validation, and manufacturing decision support.

This project is an exploratory proof-of-concept, not a production-ready industrial system.

## Project Objectives

- Analyze manufacturing production and workforce data.
- Explore correlations and potential outliers.
- Develop and compare regression models.
- Evaluate model performance using repeated cross-validation.
- Test model generalization across different production periods.
- Validate data readiness and mathematical consistency.
- Generate productivity insights and manufacturing recommendations.
- Create dashboard visualizations and an automated portfolio report.

## Dataset and Data Disclaimer

**All datasets included in this repository are synthetic demonstration data.**

They do not represent verified production records, actual factory measurements, or confidential company information.

| Dataset | Observations | Description |
|---|---:|---|
| Daily productivity | 60 | 30 Before and 30 After observations |
| Motor energy | 40 | 20 Before and 20 After observations |

Generate the demonstration datasets:

```bash
python generate_synthetic_data.py
```

Important notes:
- Before and After are simulated conditions.
- SIM identifiers are synthetic labels, not actual dates.
- Energy cost assumptions are illustrative.
- Results do not prove that a real operational intervention caused an improvement.

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Git and GitHub

## Project Workflow

| Stage | Analysis |
|---|---|
| 02 | Exploratory Data Analysis |
| 03 | Correlation and Outlier Detection |
| 04 | Feature Selection |
| 05 | Baseline Machine Learning |
| 06 | Repeated Cross-Validation |
| 07 | Model Comparison |
| 08 | Cross-Period Validation |
| 10 | Data Readiness Audit |
| 11 | Data Consistency Validation |
| 12 | Productivity Intelligence |
| 13 | Manufacturing Decision Intelligence |
| 14 | Dashboard Visualization |
| 15 | Final Portfolio Report |

## Machine Learning Models

The project evaluates four regression models:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Dummy Regressor (baseline)

Evaluation metrics:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared
- Repeated cross-validation
- Cross-period validation

### Model Comparison

Based on the repeated cross-validation results:

| Rank | Model | MAE | RMSE | R-squared |
|---:|---|---:|---:|---:|
| 1 | Linear Regression | 1,115.96 | 1,311.06 | 0.9257 |
| 2 | Random Forest | 1,248.22 | 1,489.78 | 0.9005 |
| 3 | Decision Tree | 1,504.68 | 1,905.25 | 0.8370 |
| 4 | Dummy Regressor | 4,424.86 | 5,202.81 | -0.1579 |

These results are based on synthetic data and should not be interpreted as verified industrial model performance.

## Productivity Analysis

The simulated dataset produces the following comparison:

| Indicator | Before | After |
|---|---:|---:|
| Total production (kg) | 307,775.29 | 335,567.50 |
| Total man-shifts | 197 | 171 |
| Weighted productivity (kg/man-shift) | 1,562.31 | 1,962.38 |

Simulated changes:
- Weighted productivity: +25.61%
- Total production: +9.03%
- Total man-shifts: -13.20%

These comparisons describe the generated dataset only.

## Repository Structure

```text
AI-Manufacturing-Intelligence-System/
├── data/
│   └── processed/
│       ├── daily_productivity.csv
│       └── motor_energy_before.csv
├── notebooks/
│   ├── 02_eda.py
│   ├── 03_correlation_outlier.py
│   ├── 04_feature_selection.py
│   ├── 05_baseline_model.py
│   ├── 06_model_validation.py
│   ├── 07_model_comparison.py
│   ├── 08_period_validation.py
│   ├── 10_data_readiness.py
│   ├── 11_data_consistency.py
│   ├── 12_productivity_intelligence.py
│   ├── 13_manufacturing_decision.py
│   ├── 14_dashboard_visualization.py
│   └── 15_final_portfolio_report.py
├── outputs/
├── generate_synthetic_data.py
├── SYNTHETIC_DATA_NOTICE.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/ammarnashirudin/AI-Manufacturing-Intelligence-System.git
cd AI-Manufacturing-Intelligence-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate the synthetic datasets:

```bash
python generate_synthetic_data.py
```

Run the analysis scripts in order:

```bash
python notebooks/02_eda.py
python notebooks/03_correlation_outlier.py
python notebooks/04_feature_selection.py
python notebooks/05_baseline_model.py
python notebooks/06_model_validation.py
python notebooks/07_model_comparison.py
python notebooks/08_period_validation.py
python notebooks/10_data_readiness.py
python notebooks/11_data_consistency.py
python notebooks/12_productivity_intelligence.py
python notebooks/13_manufacturing_decision.py
python notebooks/14_dashboard_visualization.py
python notebooks/15_final_portfolio_report.py
```

## Outputs

The analysis generates:

- Exploratory data analysis charts
- Correlation and outlier reports
- Feature selection results
- Machine learning evaluation results
- Cross-period validation results
- Data consistency reports
- Manufacturing decision insights
- Dashboard visualizations
- Automated final portfolio report

Generated outputs are stored in the `outputs/` directory and are excluded from the public repository.

## Limitations

- The datasets are synthetic and limited in size.
- Model performance may reflect patterns built into the data generator.
- Correlation and regression do not establish causation.
- Energy observations are not sufficient for reliable energy prediction.
- Real industrial validation is required before operational deployment.

## Future Improvements

- Integrate real and authorized manufacturing datasets.
- Add downtime, machine condition, and operating-hour variables.
- Develop time-series production forecasting.
- Build an interactive manufacturing dashboard.
- Integrate automated monitoring and AI-based alerts.
- Deploy the system as a decision-support application.

## Conclusion

This project demonstrates an end-to-end manufacturing analytics and machine learning workflow, from synthetic data generation and data validation to predictive modelling, productivity intelligence, and manufacturing decision support.

It serves as a portfolio proof-of-concept for applying data science and machine learning to manufacturing operations.

---

**Project Category:** Manufacturing Analytics | Machine Learning | Decision Support

**Project Status:** Exploratory Portfolio Project

---

## Interactive Dashboard

This project includes an interactive dashboard developed using Streamlit and Plotly.

The dashboard provides:

- Executive production and productivity overview.
- Before-and-after production analysis.
- Workforce and productivity analysis.
- Energy consumption and electricity cost analysis.
- Machine learning model performance evaluation.
- Manufacturing decision intelligence and operational insights.

### Run the Dashboard

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the dashboard:

```bash
python -m streamlit run app.py
```

Open the local URL:

```text
http://localhost:8501
```

**Synthetic Data Disclaimer:** All datasets in this portfolio are synthetic and intended for demonstration, experimentation, and educational purposes. Dashboard results do not represent verified real-world factory performance.