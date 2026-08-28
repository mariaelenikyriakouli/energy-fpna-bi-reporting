# Data Model

## Star schema

| From | To | Cardinality | Filter direction |
|---|---|---|---|
| DimDate[DateKey] | FactFinancials[DateKey] | 1:* | Single |
| DimAccount[AccountCode] | FactFinancials[AccountCode] | 1:* | Single |
| DimBusinessUnit[BusinessUnitKey] | FactFinancials[BusinessUnitKey] | 1:* | Single |
| DimRegion[RegionKey] | FactFinancials[RegionKey] | 1:* | Single |
| DimCostCenter[CostCenterKey] | FactFinancials[CostCenterKey] | 1:* | Single |

## Modeling choices

- Keep scenario as a fact-table attribute because it describes each financial observation.
- Use a dedicated Date dimension and mark it as a date table in Power BI.
- Sort `DimAccount[Account]` by `DisplayOrder`.
- Keep all financial amounts signed to make EBITDA and EBIT additive.
- Do not use bi-directional relationships.
- Create measures instead of calculated columns for reporting KPIs.
