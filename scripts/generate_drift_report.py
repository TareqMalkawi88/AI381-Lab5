from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

from src.schema import FEATURES, NUMERIC, CATEGORICAL, validate

DATA_DIR = ROOT / "data"
ARTIFACTS_DIR = ROOT / "artifacts"

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
ARTIFACTS_DIR = ROOT / "artifacts"

ARTIFACTS_DIR.mkdir(exist_ok=True)

# 1. Load and validate the original reference data
raw = pd.read_csv(DATA_DIR / "churn_v1.csv")
df = validate(raw, need_target=False)

reference = df[FEATURES].dropna().copy()

if len(reference) < 20:
    raise ValueError("Not enough rows to generate a meaningful drift report.")

# 2. Create a reproducible current dataset
current = reference.sample(
    n=len(reference),
    replace=True,
    random_state=42
).reset_index(drop=True)

# 3. Introduce intentional distribution shifts
current["tenure_months"] = (
    pd.to_numeric(current["tenure_months"]) * 0.65
).clip(lower=0)

current["monthly_charges"] = (
    pd.to_numeric(current["monthly_charges"]) * 1.30 + 15
)

current["support_calls"] = (
    pd.to_numeric(current["support_calls"]) + 2
)

rng = np.random.default_rng(42)

for column in CATEGORICAL:
    categories = reference[column].dropna().value_counts()

    if len(categories) > 1:
        shifted_category = categories.index[-1]
        mask = rng.random(len(current)) < 0.75
        current.loc[mask, column] = shifted_category

# 4. Save datasets used in the experiment
reference.to_csv(ARTIFACTS_DIR / "drift_reference.csv", index=False)
current.to_csv(ARTIFACTS_DIR / "drift_current_shifted.csv", index=False)

# 5. Run Evidently drift analysis
report = Report(metrics=[DataDriftPreset()])
snapshot = report.run(
    reference_data=reference,
    current_data=current
)

report_path = ARTIFACTS_DIR / "drift_report.html"
snapshot.save_html(str(report_path))

print("Drift analysis completed successfully.")
print(f"Reference rows: {len(reference)}")
print(f"Current rows: {len(current)}")
print(f"Report saved to: {report_path}")
