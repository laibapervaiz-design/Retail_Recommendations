from pathlib import Path
import pandas as pd

# ----------------------------------
# 1. File paths
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "retail-sales-raw.csv"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# ----------------------------------
# 2. Load original data
# ----------------------------------

df = pd.read_csv(DATA_FILE)

print("\n========== RAW DATA PROFILE ==========")
print("Original rows:", len(df))
print("Columns:", list(df.columns))

# ----------------------------------
# 3. Data preparation
# ----------------------------------

df = df.drop_duplicates().copy()

df["category"] = df["category"].astype(str).str.strip().str.title()
df["region"] = df["region"].astype(str).str.strip().str.title()

df["date"] = pd.to_datetime(
    df["date"], format="mixed", errors="coerce"
)

for col in ["quantity", "unit_price", "unit_cost", "returned"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

valid_dates = df["date"].notna()

# Financial records:
# Exclude returned orders, missing prices/costs,
# invalid dates and non-positive quantities.

financial = df[
    valid_dates
    & (df["returned"] == 0)
    & (df["quantity"] > 0)
    & df["unit_price"].notna()
    & df["unit_cost"].notna()
    & (df["unit_price"] >= 0)
    & (df["unit_cost"] >= 0)
].copy()

financial["net_sales"] = (
    financial["quantity"] * financial["unit_price"]
)

financial["total_cost"] = (
    financial["quantity"] * financial["unit_cost"]
)

financial["gross_profit"] = (
    financial["net_sales"] - financial["total_cost"]
)

# ----------------------------------
# 4. Overall financial KPIs
# ----------------------------------

total_sales = financial["net_sales"].sum()
total_cost = financial["total_cost"].sum()
total_profit = financial["gross_profit"].sum()

overall_margin = (
    total_profit / total_sales * 100 if total_sales else 0
)

valid_transactions = df[valid_dates].copy()

returned_count = (
    (valid_transactions["returned"] == 1).sum()
)

total_valid = len(valid_transactions)

return_rate = (
    returned_count / total_valid * 100 if total_valid else 0
)

print("\n========== OVERALL KPIs ==========")
print("Valid transactions:", total_valid)
print("Financial records:", len(financial))
print("Net Sales:", round(total_sales, 2))
print("Total Cost:", round(total_cost, 2))
print("Gross Profit:", round(total_profit, 2))
print("Gross Margin:", round(overall_margin, 2), "%")
print("Return Rate:", round(return_rate, 2), "%")

# ----------------------------------
# 5. Category profitability
# ----------------------------------

category_summary = financial.groupby("category").agg(
    net_sales=("net_sales", "sum"),
    total_cost=("total_cost", "sum"),
    gross_profit=("gross_profit", "sum")
).reset_index()

category_summary["gross_margin_pct"] = (
    category_summary["gross_profit"]
    / category_summary["net_sales"] * 100
)

category_summary = category_summary.sort_values(
    "gross_margin_pct"
)

print("\n========== CATEGORY PROFITABILITY ==========")
print(category_summary.round(2).to_string(index=False))

# ----------------------------------
# 6. Regional profitability
# ----------------------------------

region_summary = financial.groupby("region").agg(
    net_sales=("net_sales", "sum"),
    total_cost=("total_cost", "sum"),
    gross_profit=("gross_profit", "sum")
).reset_index()

region_summary["gross_margin_pct"] = (
    region_summary["gross_profit"]
    / region_summary["net_sales"] * 100
)

region_summary = region_summary.sort_values(
    "gross_margin_pct"
)

print("\n========== REGIONAL PROFITABILITY ==========")
print(region_summary.round(2).to_string(index=False))

# ----------------------------------
# 7. Recommendation scenario estimates
# ----------------------------------

# Scenario 1:
# Increase Office category prices by 2%.
# Assumption: sales volume and unit costs remain unchanged.

office = financial[financial["category"] == "Office"]

office_sales = office["net_sales"].sum()
office_price_impact = office_sales * 0.02

# Scenario 2:
# Reduce South region unit costs by 2%.
# Assumption: sales volume and selling prices remain unchanged.

south = financial[financial["region"] == "South"]

south_cost = south["total_cost"].sum()
south_cost_impact = south_cost * 0.02

# Scenario 3:
# Prevent 10% of currently returned transactions.
# Assumption: prevented returns become retained sales,
# with the same recorded price and cost.

returned = df[
    valid_dates
    & (df["returned"] == 1)
    & (df["quantity"] > 0)
    & df["unit_price"].notna()
    & df["unit_cost"].notna()
    & (df["unit_price"] >= 0)
    & (df["unit_cost"] >= 0)
].copy()

returned["potential_profit"] = (
    returned["quantity"]
    * (returned["unit_price"] - returned["unit_cost"])
)

return_profit_base = returned["potential_profit"].sum()
return_recovery_impact = return_profit_base * 0.10

recommendations = pd.DataFrame([
    {
        "recommendation": "Review Office category pricing",
        "assumption": "2% price increase; volume and costs unchanged",
        "estimated_profit_impact": office_price_impact
    },
    {
        "recommendation": "Reduce South region costs",
        "assumption": "2% cost reduction; volume and prices unchanged",
        "estimated_profit_impact": south_cost_impact
    },
    {
        "recommendation": "Reduce avoidable returns",
        "assumption": "Prevent 10% of returns; retained sales keep recorded economics",
        "estimated_profit_impact": return_recovery_impact
    }
])

recommendations = recommendations.sort_values(
    "estimated_profit_impact",
    ascending=False
)

print("\n========== RANKED RECOMMENDATIONS ==========")
print(recommendations.round(2).to_string(index=False))

# ----------------------------------
# 8. Save analysis outputs
# ----------------------------------

category_summary.to_csv(
    REPORT_DIR / "category-profitability.csv",
    index=False
)

region_summary.to_csv(
    REPORT_DIR / "region-profitability.csv",
    index=False
)

recommendations.to_csv(
    REPORT_DIR / "recommendation-scenarios.csv",
    index=False
)

print("\n========== FILES SAVED ==========")
print("category-profitability.csv")
print("region-profitability.csv")
print("recommendation-scenarios.csv")

print("\nAnalysis completed successfully!")