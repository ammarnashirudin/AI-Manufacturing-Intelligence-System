
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# 1. CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs"

st.set_page_config(
    page_title="AI Manufacturing Intelligence",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

@st.cache_data
def load_csv(path):
    """Read a CSV file and return None if unavailable."""
    if not path.exists():
        return None

    try:
        return pd.read_csv(path)
    except Exception as error:
        st.warning(f"Could not read {path.name}: {error}")
        return None


def load_output(relative_path):
    return load_csv(OUTPUT_DIR / relative_path)


def format_number(value, decimals=2):
    if pd.isna(value):
        return "-"
    return f"{value:,.{decimals}f}"


def format_integer(value):
    if pd.isna(value):
        return "-"
    return f"{value:,.0f}"


def show_missing_file(filename):
    st.warning(
        f"File belum ditemukan: `{filename}`. "
        "Pastikan tahapan pipeline terkait sudah dijalankan."
    )


# ============================================================
# 3. LOAD DATA
# ============================================================

productivity = load_csv(DATA_DIR / "daily_productivity.csv")
energy = load_csv(DATA_DIR / "motor_energy_before.csv")

dashboard_summary = load_output("dashboard/dashboard_summary.csv")
decision_summary = load_output(
    "manufacturing_decision/decision_summary.csv"
)
manufacturing_insights = load_output(
    "manufacturing_decision/manufacturing_insights.csv"
)
model_ranking = load_output("model_comparison/model_ranking.csv")
model_evaluation = load_output("baseline_model/model_evaluation.csv")
period_validation = load_output(
    "period_validation/period_validation_results.csv"
)
productivity_distribution = load_output(
    "productivity_intelligence/productivity_distribution.csv"
)
consistency = load_output(
    "data_validation/productivity_consistency.csv"
)


# ============================================================
# 4. VALIDATE MAIN DATA
# ============================================================

st.title("🏭 AI Manufacturing Intelligence System")
st.caption(
    "Interactive analytics dashboard for fine tawas powder manufacturing"
)

st.warning(
    "DEMO PROJECT — Dataset yang digunakan merupakan data sintetis "
    "(simulasi), bukan catatan produksi aktual dari pabrik."
)

if productivity is None or productivity.empty:
    st.error("Dataset daily_productivity.csv tidak ditemukan atau kosong.")
    st.stop()

required_columns = {
    "period",
    "production_kg",
    "operator_man_shifts",
    "productivity_kg_per_man_shift",
}

missing_columns = required_columns - set(productivity.columns)

if missing_columns:
    st.error(f"Kolom dataset tidak lengkap: {sorted(missing_columns)}")
    st.stop()

productivity["production_kg"] = pd.to_numeric(
    productivity["production_kg"], errors="coerce"
)
productivity["operator_man_shifts"] = pd.to_numeric(
    productivity["operator_man_shifts"], errors="coerce"
)
productivity["productivity_kg_per_man_shift"] = pd.to_numeric(
    productivity["productivity_kg_per_man_shift"], errors="coerce"
)

productivity = productivity.dropna(
    subset=[
        "period",
        "production_kg",
        "operator_man_shifts",
        "productivity_kg_per_man_shift",
    ]
)


# ============================================================
# 5. SIDEBAR FILTER
# ============================================================

st.sidebar.title("Dashboard Controls")

available_periods = ["All"] + sorted(
    productivity["period"].dropna().unique().tolist()
)

selected_period = st.sidebar.selectbox(
    "Select Production Period",
    available_periods,
)

if selected_period == "All":
    filtered_data = productivity.copy()
else:
    filtered_data = productivity[
        productivity["period"] == selected_period
    ].copy()

st.sidebar.divider()
st.sidebar.caption("AI Manufacturing Intelligence System")
st.sidebar.caption("Synthetic manufacturing demonstration")


# ============================================================
# 6. CALCULATE KPIs
# ============================================================

total_production = filtered_data["production_kg"].sum()
total_man_shifts = filtered_data["operator_man_shifts"].sum()

weighted_productivity = (
    total_production / total_man_shifts
    if total_man_shifts > 0
    else 0
)

observation_count = len(filtered_data)


# ============================================================
# 7. EXECUTIVE OVERVIEW
# ============================================================

st.header("1. Executive Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Production",
    f"{format_number(total_production)} kg",
)

col2.metric(
    "Weighted Productivity",
    f"{format_number(weighted_productivity)} kg/man-shift",
)

col3.metric(
    "Total Man-Shifts",
    format_integer(total_man_shifts),
)

col4.metric(
    "Observations",
    format_integer(observation_count),
)

st.divider()


# ============================================================
# 8. PRODUCTION ANALYSIS
# ============================================================

st.header("2. Production Analysis")

left, right = st.columns(2)

with left:
    production_by_period = (
        filtered_data.groupby("period", as_index=False)
        ["production_kg"].sum()
    )

    fig = px.bar(
        production_by_period,
        x="period",
        y="production_kg",
        color="period",
        title="Total Production by Period",
        labels={
            "period": "Production Period",
            "production_kg": "Production (kg)",
        },
        text_auto=".2s",
    )

    st.plotly_chart(fig, width='stretch')

with right:
    fig = px.box(
        filtered_data,
        x="period",
        y="production_kg",
        color="period",
        title="Production Distribution",
        labels={
            "period": "Production Period",
            "production_kg": "Production (kg)",
        },
    )

    st.plotly_chart(fig, width='stretch')

if "date_label" in filtered_data.columns:
    fig = px.line(
        filtered_data.sort_values("date_label"),
        x="date_label",
        y="production_kg",
        color="period",
        markers=True,
        title="Production Observation Trend",
        labels={
            "date_label": "Observation",
            "production_kg": "Production (kg)",
        },
    )

    st.plotly_chart(fig, width='stretch')

st.divider()


# ============================================================
# 9. PRODUCTIVITY ANALYSIS
# ============================================================

st.header("3. Productivity Analysis")

left, right = st.columns(2)

with left:
    productivity_by_period = (
        filtered_data.groupby("period", as_index=False)
        .apply(
            lambda group: pd.Series(
                {
                    "weighted_productivity": (
                        group["production_kg"].sum()
                        / group["operator_man_shifts"].sum()
                        if group["operator_man_shifts"].sum() > 0
                        else 0
                    )
                }
            ),
            include_groups=False,
        )
    )

    if not productivity_by_period.empty:
        fig = px.bar(
            productivity_by_period,
            x="period",
            y="weighted_productivity",
            color="period",
            title="Weighted Productivity by Period",
            labels={
                "period": "Period",
                "weighted_productivity": "kg/man-shift",
            },
            text_auto=".2f",
        )

        st.plotly_chart(fig, width='stretch')

with right:
    fig = px.box(
        filtered_data,
        x="period",
        y="productivity_kg_per_man_shift",
        color="period",
        title="Productivity Distribution",
        labels={
            "period": "Period",
            "productivity_kg_per_man_shift": "kg/man-shift",
        },
    )

    st.plotly_chart(fig, width='stretch')

st.subheader("Productivity Data")

st.dataframe(
    filtered_data,
    width='stretch',
    hide_index=True,
)

st.divider()


# ============================================================
# 10. ENERGY ANALYSIS
# ============================================================

st.header("4. Energy Analysis")

if energy is None or energy.empty:
    show_missing_file("data/processed/motor_energy_before.csv")
else:
    energy_data = energy.copy()

    numeric_energy_columns = [
        "current_A",
        "voltage_V",
        "production_kg_per_hour_source",
        "energy_kwh_per_shift_source",
        "electricity_cost_per_shift_IDR_source",
    ]

    for column in numeric_energy_columns:
        if column in energy_data.columns:
            energy_data[column] = pd.to_numeric(
                energy_data[column], errors="coerce"
            )

    if selected_period != "All" and "condition" in energy_data.columns:
        energy_data = energy_data[
            energy_data["condition"].str.lower()
            == selected_period.lower()
        ]

    if energy_data.empty:
        st.info("Tidak ada data energi untuk periode yang dipilih.")
    else:
        col1, col2, col3 = st.columns(3)

        if "energy_kwh_per_shift_source" in energy_data.columns:
            col1.metric(
                "Average Energy",
                f"{format_number(energy_data['energy_kwh_per_shift_source'].mean())} kWh/shift",
            )

        if "electricity_cost_per_shift_IDR_source" in energy_data.columns:
            col2.metric(
                "Average Electricity Cost",
                f"Rp {format_number(energy_data['electricity_cost_per_shift_IDR_source'].mean(), 0)}",
            )

        if "current_A" in energy_data.columns:
            col3.metric(
                "Average Motor Current",
                f"{format_number(energy_data['current_A'].mean())} A",
            )

        left, right = st.columns(2)

        with left:
            if {
                "condition",
                "energy_kwh_per_shift_source",
            }.issubset(energy_data.columns):
                fig = px.box(
                    energy_data,
                    x="condition",
                    y="energy_kwh_per_shift_source",
                    color="condition",
                    title="Energy Consumption by Condition",
                    labels={
                        "condition": "Condition",
                        "energy_kwh_per_shift_source": "kWh/shift",
                    },
                )
                st.plotly_chart(fig, width='stretch')

        with right:
            if {
                "condition",
                "electricity_cost_per_shift_IDR_source",
            }.issubset(energy_data.columns):
                fig = px.box(
                    energy_data,
                    x="condition",
                    y="electricity_cost_per_shift_IDR_source",
                    color="condition",
                    title="Electricity Cost by Condition",
                    labels={
                        "condition": "Condition",
                        "electricity_cost_per_shift_IDR_source": "Cost (IDR/shift)",
                    },
                )
                st.plotly_chart(fig, width='stretch')

        st.caption(
            "Energy and electricity-cost figures are based on synthetic "
            "demonstration data and should not be interpreted as actual "
            "factory energy savings."
        )

st.divider()


# ============================================================
# 11. MACHINE LEARNING PERFORMANCE
# ============================================================

st.header("5. Machine Learning Performance")

if model_ranking is not None and not model_ranking.empty:
    st.subheader("Model Ranking — Cross Validation")

    st.dataframe(
        model_ranking,
        width='stretch',
        hide_index=True,
    )

    if {"model", "MAE_mean", "RMSE_mean", "R2_mean"}.issubset(
        model_ranking.columns
    ):
        metric_choice = st.selectbox(
            "Select Model Evaluation Metric",
            ["MAE_mean", "RMSE_mean", "R2_mean"],
        )

        fig = px.bar(
            model_ranking.sort_values(metric_choice),
            x="model",
            y=metric_choice,
            color="model",
            title=f"Model Comparison — {metric_choice}",
            labels={
                "model": "Machine Learning Model",
                metric_choice: metric_choice,
            },
            text_auto=".3f",
        )

        st.plotly_chart(fig, width='stretch')
else:
    show_missing_file("outputs/model_comparison/model_ranking.csv")


left, right = st.columns(2)

with left:
    st.subheader("Baseline Model Evaluation")

    if model_evaluation is not None:
        st.dataframe(
            model_evaluation,
            width='stretch',
            hide_index=True,
        )
    else:
        show_missing_file("outputs/baseline_model/model_evaluation.csv")

with right:
    st.subheader("Cross-Period Validation")

    if period_validation is not None:
        st.dataframe(
            period_validation,
            width='stretch',
            hide_index=True,
        )
    else:
        show_missing_file(
            "outputs/period_validation/period_validation_results.csv"
        )

st.caption(
    "Model metrics describe performance on synthetic data. "
    "They do not establish generalization to real factory operations."
)

st.divider()


# ============================================================
# 12. MANUFACTURING DECISION INTELLIGENCE
# ============================================================

st.header("6. Manufacturing Decision Intelligence")

if decision_summary is not None and not decision_summary.empty:
    st.subheader("Operational Summary")

    st.dataframe(
        decision_summary,
        width='stretch',
        hide_index=True,
    )
else:
    show_missing_file(
        "outputs/manufacturing_decision/decision_summary.csv"
    )


if manufacturing_insights is not None and not manufacturing_insights.empty:
    st.subheader("Manufacturing Insights")

    for _, row in manufacturing_insights.iterrows():
        with st.expander(str(row.get("category", "Insight"))):
            st.write("**Finding**")
            st.write(row.get("finding", "-"))

            st.write("**Recommendation**")
            st.write(row.get("recommendation", "-"))
else:
    show_missing_file(
        "outputs/manufacturing_decision/manufacturing_insights.csv"
    )


# ============================================================
# 13. DATA QUALITY
# ============================================================

st.header("7. Data Quality & Consistency")

if consistency is not None and not consistency.empty:
    total_checked = len(consistency)

    if "is_consistent" in consistency.columns:
        consistent_count = (
            consistency["is_consistent"]
            .astype(str)
            .str.lower()
            .isin(["true", "1"])
            .sum()
        )

        inconsistent_count = total_checked - consistent_count

        col1, col2, col3 = st.columns(3)

        col1.metric("Records Checked", format_integer(total_checked))
        col2.metric("Consistent Records", format_integer(consistent_count))
        col3.metric("Inconsistent Records", format_integer(inconsistent_count))

        st.dataframe(
            consistency,
            width='stretch',
            hide_index=True,
        )
else:
    show_missing_file(
        "outputs/data_validation/productivity_consistency.csv"
    )


# ============================================================
# 14. FOOTER
# ============================================================

st.divider()

st.caption(
    "AI Manufacturing Intelligence System | "
    "Portfolio Demonstration | Synthetic Data Only"
)
