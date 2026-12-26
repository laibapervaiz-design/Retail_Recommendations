
from pathlib import Path
import pandas as pd

# ----------------------------------
# 1. Paths
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "retail-sales-raw.csv"
REPORT_DIR = BASE_DIR / "reports"
EVIDENCE_DIR = BASE_DIR / "evidence"

REPORT_DIR.mkdir(exist_ok=True)
EVIDENCE_DIR.mkdir(exist_ok=True)

results = []

# ----------------------------------
# 2. T01 - Normal input
# ----------------------------------

df = pd.read_csv(DATA_FILE)

expected = "525 rows loaded successfully"
observed = f"{len(df)} rows loaded successfully"

passed = (
    len(df) == 525
    and "quantity" in df.columns
    and "returned" in df.columns
)

results.append({
    "test_id": "T01",
    "test_case": "Normal input",
    "expected": expected,
    "observed": observed,
    "pass_fail": "PASS" if passed else "FAIL",
    "evidence": "Original raw CSV loaded and row count checked"
})

# ----------------------------------
# 3. T02 - Empty input
# ----------------------------------

empty_df = pd.DataFrame()

expected = "Empty dataset detected"
observed = (
    "Empty dataset detected"
    if empty_df.empty
    else "Dataset is not empty"
)

passed = empty_df.empty

results.append({
    "test_id": "T02",
    "test_case": "Missing or empty input",
    "expected": expected,
    "observed": observed,
    "pass_fail": "PASS" if passed else "FAIL",
    "evidence": "Empty DataFrame test"
})

# ----------------------------------
# 4. T03 - Constraint violation
# ----------------------------------

test_df = df.copy()

# Insert an invalid negative quantity
test_df.loc[0, "quantity"] = -5

test_df["quantity"] = pd.to_numeric(
    test_df["quantity"], errors="coerce"
)

invalid_count = (
    (test_df["quantity"] <= 0)
    | test_df["quantity"].isna()
).sum()

expected = "Negative quantity detected"
observed = (
    f"{invalid_count} invalid quantity record(s) detected"
)

passed = invalid_count >= 1

results.append({
    "test_id": "T03",
    "test_case": "Constraint violation",
    "expected": expected,
    "observed": observed,
    "pass_fail": "PASS" if passed else "FAIL",
    "evidence": "Test copy modified with negative quantity; original CSV unchanged"
})

# ----------------------------------
# 5. Save validation results
# ----------------------------------

validation_results = pd.DataFrame(results)

validation_results.to_csv(
    REPORT_DIR / "validation-results.csv",
    index=False
)

print("\n========== VALIDATION RESULTS ==========")
print(validation_results.to_string(index=False))

print("\n========== VALIDATION SUMMARY ==========")
print("Passed:", (validation_results["pass_fail"] == "PASS").sum())
print("Failed:", (validation_results["pass_fail"] == "FAIL").sum())

print("\nValidation results saved successfully!")
