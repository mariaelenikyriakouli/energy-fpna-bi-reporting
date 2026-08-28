# Business Requirements

**Prepared by:** Maria Eleni Kyriakouli

## Objective
Create a monthly financial management reporting solution for a diversified energy company.

## Stakeholders
- CFO / Finance Director
- FP&A / Controlling
- Business Unit Directors
- Operations leadership

## Required outputs
1. Monthly P&L with Actual, Budget, Variance € and Variance %.
2. YTD and prior-year comparison.
3. Executive KPI view.
4. Variance drilldown by account, business unit, region and cost center.
5. Forecast visibility for the remainder of 2026.
6. CAPEX project evaluation using NPV, IRR and payback.
7. Reproducible data-quality checks.

## Reporting logic
Revenue is stored as positive. Expenses are stored as negative. Therefore:
- positive `Actual - Budget` is favorable for both higher revenue and lower expense;
- negative `Actual - Budget` is unfavorable.

## Refresh boundary
2026 Actuals are available through July. August-December are represented as Forecast.
