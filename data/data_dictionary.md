# Data Dictionary

## FactFinancials

| Column | Description |
|---|---|
| TransactionID | Synthetic unique row identifier |
| DateKey | YYYYMMDD key linked to DimDate |
| Date | First day of the financial month |
| Year / MonthNumber / Month | Reporting period attributes |
| Scenario | Budget, Actual or Forecast |
| Company | Synthetic company name |
| BusinessUnitKey | FK to DimBusinessUnit |
| RegionKey | FK to DimRegion |
| CostCenterKey | FK to DimCostCenter |
| AccountCode | FK to DimAccount |
| AmountEUR | Signed P&L amount. Revenue positive, costs/expenses negative |
| VolumeMWh | Illustrative volume for electricity/gas revenue lines |
| PriceEURPerMWh | Illustrative realized price for electricity/gas lines |

## DimAccount

`PnLGroup` is one of Revenue, COGS, OPEX or D&A. `DisplayOrder` supports a controlled P&L sort order.

## Scenario coverage

- 2024-2025: Actual + Budget
- 2026 Jan-Jul: Actual + Budget
- 2026 Aug-Dec: Forecast + Budget

All values are synthetic and generated solely for portfolio demonstration.
