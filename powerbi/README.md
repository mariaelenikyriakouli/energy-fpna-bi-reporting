# Power BI Build Guide

## 1. Load data
Create a text parameter named `ParameterProjectPath` containing the local clone path. Create one query per file using the scripts in `power_query/`.

Load:
- FactFinancials
- DimDate
- DimAccount
- DimBusinessUnit
- DimRegion
- DimCostCenter

## 2. Relationships
Create one-to-many, single-direction relationships from each dimension to FactFinancials.

## 3. Date model
Mark `DimDate[Date]` as the date table. Sort Month by MonthNumber. Sort Account by DisplayOrder.

## 4. Measures
Create a dedicated `_Measures` table and paste measures from `measures.dax`.

## 5. Report pages

### Executive Overview
Cards:
- Revenue Actual
- EBITDA Actual
- EBITDA Margin %
- Variance €
- Variance %

Charts:
- Monthly Actual vs Budget Revenue
- Monthly EBITDA Actual vs Budget
- OPEX by account
- Variance waterfall

Slicers:
- Year
- Month
- Business Unit
- Region

### Management P&L
Use a matrix:
- Rows: PnLSection > Account
- Values: Actual, Budget, Variance €, Variance %, Actual PY, YoY %

### Budget vs Actual
- Waterfall by Account
- Matrix by Business Unit and Cost Center
- Decomposition tree for EBITDA variance

### Business Unit Performance
- Revenue and EBITDA by BU
- Region heatmap
- Cost-center variance table

### CAPEX Evaluation
Use `fact_capex_cashflows.csv` and `capex_project_summary.csv`.
Show NPV, IRR, payback and recommendation.

## 6. Formatting
Import `theme/energy-finance-theme.json`.

## Portfolio note
Commit the PBIP source folder if you later save the report as a Power BI Project. Do not commit Power BI cache files.
