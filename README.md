# AI Manufacturing Intelligence System

### Exploratory Manufacturing Analytics and Machine Learning with Python

## Project Overview

AI Manufacturing Intelligence System is an exploratory data analytics and machine learning project focused on manufacturing productivity analysis.

The project demonstrates how Python can be used to understand production data, evaluate labor productivity, compare regression models, validate model performance, and generate operational insights.

This project is developed as a portfolio proof-of-concept for applying data science and machine learning techniques to manufacturing operations.

## Objectives

- Perform exploratory data analysis on manufacturing data.
- Evaluate production and labor productivity.
- Identify correlations and potential outliers.
- Develop baseline machine learning models.
- Compare regression algorithms using cross-validation.
- Evaluate model generalization across different production periods.
- Generate manufacturing insights and visualizations.

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Visual Studio Code
- Git and GitHub

## Project Workflow

1. Data understanding
2. Exploratory data analysis
3. Correlation and outlier analysis
4. Feature selection
5. Baseline machine learning
6. Repeated cross-validation
7. Model comparison
8. Cross-period validation
9. Prediction error analysis
10. Data readiness audit
11. Data consistency validation
12. Productivity intelligence
13. Manufacturing decision intelligence
14. Dashboard visualization
15. Final portfolio report

## Machine Learning Approach

The project explores regression models for production analysis:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Dummy Regressor as a baseline

Model evaluation uses:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)
- Repeated cross-validation
- Cross-period validation

The models are intended for exploratory analysis and learning, not direct operational deployment.

## Repository Structure

```text
tawas_ml_project/
├── notebooks/
│   ├── 01_data_understanding.ipynb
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
├── .gitignore
├── requirements.txt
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

Prepare the required input datasets in the appropriate `data/processed/` directory before running the analysis scripts.

Run an analysis script:

```bash
python notebooks/02_eda.py
```

Generate dashboard visualizations:

```bash
python notebooks/14_dashboard_visualization.py
```

Generate the final report:

```bash
python notebooks/15_final_portfolio_report.py
```

## Data Privacy

The original manufacturing datasets and generated analytical outputs are excluded from this public repository.

Users must provide their own authorized datasets following the expected input structure.

No confidential production records should be published without appropriate permission.

## Limitations

- The project uses a limited exploratory dataset.
- Energy observations are insufficient for reliable energy prediction.
- Source data consistency requires verification.
- Cross-period model generalization remains a challenge.
- Further data collection and validation are required before operational deployment.

## Future Improvements

- Expand the manufacturing dataset.
- Include additional operational variables such as downtime and operating hours.
- Improve model validation using future production observations.
- Develop an interactive dashboard.
- Integrate automated monitoring and reporting workflows.

## Conclusion

This project demonstrates an end-to-end exploratory workflow combining manufacturing analytics, machine learning evaluation, productivity intelligence, and decision-support reporting.

It serves as a foundation for further development of data-driven manufacturing intelligence systems.

---

**Project Category:** Manufacturing Analytics | Machine Learning | Decision Support

**Project Status:** Exploratory Portfolio Project