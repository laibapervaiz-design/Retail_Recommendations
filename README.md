# Retail Profitability — Quantified Recommendations

## 1. Project Overview

This project analyzes a fictional retail sales dataset to identify and rank three opportunities for gross-profit improvement.

The analysis covers January to May 2026.

## 2. Input Files

- `retail-sales-raw.csv` — Original simulated retail dataset containing 525 records.
- `Retail_Analysis.xlsx` — Supporting workbook from Task 2.

## 3. Tools and Technologies

- Python 3.13
- Pandas
- OpenPyXL
- Microsoft PowerPoint
- Visual Studio Code

## 4. Analysis Methodology

- Removed exact duplicate records.
- Standardized category and region names.
- Excluded invalid dates from financial analysis.
- Excluded returned transactions and records with missing financial inputs from financial calculations.
- Calculated net sales, total cost, gross profit and gross margin.
- Compared category and regional profitability.
- Developed three illustrative improvement scenarios.

## 5. Key Results

| Metric | Result |
|---|---:|
| Original Records | 525 |
| Valid Transactions | 490 |
| Financial Records | 444 |
| Net Sales | 699,180.00 |
| Gross Profit | 244,662.88 |
| Gross Margin | 34.99% |
| Return Rate | 7.96% |

## 6. Ranked Recommendations

1. Review Office category pricing — estimated impact: 3,448.40.
2. Reduce avoidable returns — estimated impact: 2,056.72.
3. Reduce South region costs — estimated impact: 1,891.81.

All impacts are illustrative estimates based on stated assumptions, not guaranteed financial outcomes.

## 7. Validation

Three validation cases were completed:

- T01: Normal input — PASS.
- T02: Empty input — PASS.
- T03: Negative quantity constraint violation — PASS.

Validation results are saved in `reports/validation-results.csv`.

## 8. How to Run

Open the project folder in Visual Studio Code.

Install the required libraries:

`py -3.13 -m pip install pandas openpyxl`

Run the analysis:

`py -3.13 scripts/recommendation_analysis.py`

Run validation:

`py -3.13 scripts/validate_recommendations.py`

## 9. Output Files

- `category-profitability.csv`
- `region-profitability.csv`
- `recommendation-scenarios.csv`
- `validation-results.csv`
- `Decision_Memo.md`
- `Retail_Profitability_Recommendations.pptx`

## 10. Assumptions and Limitations

- The dataset is fictional and used for educational purposes.
- The pricing scenario assumes a 2% price increase without a change in sales volume or unit costs.
- The return scenario assumes 10% of returns can be prevented and those transactions become retained sales.
- The regional cost scenario assumes a 2% reduction in costs without changing sales volume or selling prices.
- The scenarios may overlap and should not be combined as a guaranteed forecast.
- Actual implementation would require further business testing and monitoring.