
from pathlib import Path

import numpy as np
import pandas as pd


# ============================================================
# AI MANUFACTURING INTELLIGENCE SYSTEM
# SYNTHETIC DATA GENERATOR
# ============================================================

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data" / "processed"
DATA_DIR.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)


# ============================================================
# 1. SYNTHETIC DAILY PRODUCTIVITY DATA
# ============================================================

records = []

period_configs = {
    "before": {
        "base_rate": 1500,
        "shift_options": [1, 2, 3],
    },
    "after": {
        "base_rate": 1900,
        "shift_options": [1, 2, 3],
    },
}

counter = 1

for period, config in period_configs.items():

    for _ in range(30):

        shift_count = int(
            rng.choice(config["shift_options"])
        )

        workers_per_shift = int(
            rng.choice([2, 3, 4])
        )

        operator_man_shifts = (
            shift_count * workers_per_shift
        )

        noise = rng.normal(0, 350)

        production_kg = (
            config["base_rate"] * operator_man_shifts
            + 200 * shift_count
            + noise
        )

        production_kg = max(
            100,
            round(production_kg, 2)
        )

        productivity = (
            production_kg / operator_man_shifts
        )

        records.append({
            "date_label": f"SIM-{counter:03d}",
            "period": period,
            "production_kg": production_kg,
            "shift_count": shift_count,
            "operator_man_shifts": operator_man_shifts,
            "productivity_kg_per_man_shift": round(
                productivity, 2
            ),
        })

        counter += 1


productivity_df = pd.DataFrame(records)

productivity_df.to_csv(
    DATA_DIR / "daily_productivity.csv",
    index=False
)


# ============================================================
# 2. SYNTHETIC MOTOR ENERGY DATA
# ============================================================

energy_records = []

for condition in ["Before", "After"]:

    for _ in range(20):

        current = rng.uniform(8.0, 12.0)
        voltage = rng.uniform(375.0, 385.0)

        if condition == "Before":
            production_rate = rng.normal(650, 45)
            energy = rng.normal(29, 2)
        else:
            production_rate = rng.normal(750, 50)
            energy = rng.normal(27, 2)

        energy = max(1, energy)

        # Placeholder biaya sintetis.
        # Bukan tarif listrik aktual.
        synthetic_rate = 1400

        electricity_cost = (
            energy * synthetic_rate
        )

        energy_records.append({
            "condition": condition,
            "current_A": round(current, 2),
            "voltage_V": round(voltage, 2),
            "production_kg_per_hour_source": round(
                max(1, production_rate), 2
            ),
            "energy_kwh_per_shift_source": round(
                energy, 2
            ),
            "electricity_cost_per_shift_IDR_source": round(
                electricity_cost, 2
            ),
        })


energy_df = pd.DataFrame(energy_records)

energy_df.to_csv(
    DATA_DIR / "motor_energy_before.csv",
    index=False
)


# ============================================================
# 3. SYNTHETIC DATA NOTICE
# ============================================================

notice = """
# Synthetic Data Notice

This repository uses fully synthetic demonstration data.

- No actual company production records are included.
- No actual motor measurements are included.
- Values are generated programmatically for demonstration.
- SIM labels are synthetic observation identifiers, not dates.
- Electricity costs use an arbitrary placeholder rate.
- Before and After values are simulated scenarios, not verified
  operational improvements.

These datasets must not be interpreted as real industrial
measurements or evidence of actual manufacturing performance.
"""

(ROOT / "SYNTHETIC_DATA_NOTICE.md").write_text(
    notice.strip() + "\n",
    encoding="utf-8"
)


# ============================================================
# 4. BASIC VALIDATION
# ============================================================

assert len(productivity_df) == 60
assert set(productivity_df["period"]) == {
    "before", "after"
}

calculated = (
    productivity_df["production_kg"]
    / productivity_df["operator_man_shifts"]
)

assert np.allclose(
    calculated,
    productivity_df["productivity_kg_per_man_shift"],
    atol=0.01
)

assert len(energy_df) == 40

print("=" * 60)
print("SYNTHETIC DATA GENERATED SUCCESSFULLY")
print("=" * 60)

print("\nPRODUCTIVITY DATA")
print(productivity_df.head())
print("\nJumlah observasi:", len(productivity_df))
print(productivity_df["period"].value_counts())

print("\nENERGY DATA")
print(energy_df.head())
print("\nJumlah observasi:", len(energy_df))

print("\nFile tersimpan di:")
print(DATA_DIR)

print("\nValidasi produktivitas: PASSED")
print("Synthetic data notice: CREATED")
