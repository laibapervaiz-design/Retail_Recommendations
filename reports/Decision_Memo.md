# Retail Profitability Improvement — Decision Memo

**Project:** Simulated Retail Profitability Analysis  
**Reporting Period:** January–May 2026  
**Prepared for:** Management  
**Purpose:** Identify and prioritize three opportunities to improve gross profit.

## 1. Decision Requested

Management is requested to prioritize three potential margin-improvement initiatives:

1. Review pricing in the Office category.
2. Reduce avoidable product returns.
3. Review and reduce operating costs in the South region.

The estimated financial impacts are illustrative scenarios based on the available practice dataset, not guaranteed outcomes.

## 2. Key Financial Findings

The analysis was based on 525 original records. After removing exact duplicate rows and excluding invalid-date records, 490 valid transactions remained.

| KPI | Result |
|---|---:|
| Valid Transactions | 490 |
| Financial Records | 444 |
| Net Sales | 699,180.00 |
| Total Cost | 454,517.12 |
| Gross Profit | 244,662.88 |
| Gross Margin | 34.99% |
| Return Rate | 7.96% |

Financial calculations exclude returned transactions, missing financial inputs and invalid quantities.

## 3. Key Business Findings

**Finding 1 — Office category has the lowest gross margin.**

- Office gross margin: 33.91%.
- Office net sales: 172,420.00.
- Home has the highest category margin at 36.02%.

**Business decision:** Review Office product pricing, discounts and supplier costs.

**Finding 2 — South region has the lowest gross margin.**

- South gross margin: 33.57%.
- South net sales: 142,400.00.
- North has the highest regional margin at 36.17%.

**Business decision:** Review regional purchasing costs, discounting and operating practices.

**Finding 3 — Returns represent an improvement opportunity.**

- Returned transactions: 39.
- Return rate: 7.96%.

**Business decision:** Investigate return reasons and introduce product-quality, packaging and order-accuracy improvements.

## 4. Ranked Recommendations and Estimated Impact

### Priority 1 — Review Office Category Pricing

**Scenario assumption:** Increase Office selling prices by 2%, assuming sales volume and unit costs remain unchanged.

- Office net sales: 172,420.00.
- Estimated additional gross profit: **3,448.40**.

**Proposed action:** Review product-level prices, discounts and customer demand before implementing any price changes.

### Priority 2 — Reduce Avoidable Returns

**Scenario assumption:** Prevent 10% of returned transactions, assuming prevented returns become retained sales with the same recorded selling prices and costs.

- Estimated additional gross profit: **2,056.72**.

**Proposed action:** Analyze return reasons, improve product descriptions and strengthen quality and order-accuracy checks.

### Priority 3 — Reduce South Region Costs

**Scenario assumption:** Reduce the recorded cost base of South region financial transactions by 2%, with sales volume and selling prices unchanged.

- South region total cost: 94,590.51.
- Estimated additional gross profit: **1,891.81**.

**Proposed action:** Review supplier terms, purchasing efficiency and regional discount practices.

## 5. Risks and Limitations

- The dataset is fictional and represents a simulated retail case.
- Scenario estimates are not guaranteed financial outcomes.
- The price scenario assumes no reduction in sales volume.
- The cost scenario assumes no impact on product quality or sales.
- The return scenario assumes prevented returns become retained sales.
- The three scenarios may overlap and should not be added together as a combined forecast.
- Actual implementation requires further product-level, customer-level and operational analysis.

## 6. Recommended Next Steps

1. Review Office product pricing and demand sensitivity.
2. Identify the main causes of returned transactions.
3. Investigate South region cost differences.
4. Pilot improvements before wider implementation.
5. Compare actual results against the scenario assumptions.

## 7. Validation and Reproducibility

Three validation tests were completed successfully:

| Test | Expected Result | Observed Result | Status |
|---|---|---|---|
| T01 Normal input | 525 rows loaded | 525 rows loaded | PASS |
| T02 Empty input | Empty dataset detected | Empty dataset detected | PASS |
| T03 Constraint violation | Negative quantity detected | 1 invalid quantity detected | PASS |

Supporting files:

- `category-profitability.csv`
- `region-profitability.csv`
- `recommendation-scenarios.csv`
- `validation-results.csv`

Analysis scripts:

- `recommendation_analysis.py`
- `validate_recommendations.py`

**Conclusion:** The Office category pricing review is the highest estimated-impact opportunity under the stated assumptions. Management should validate demand, return causes and regional costs before implementing the proposed improvements.