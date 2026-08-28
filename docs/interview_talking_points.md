# Interview Talking Points

**Author:** Maria Eleni Kyriakouli

## 60-second project explanation

"I built a synthetic FP&A and Business Intelligence case for an energy company. I designed a star schema, created Actual/Budget/Forecast data, built the management P&L logic, wrote Power Query transformations and DAX measures, and created a CAPEX evaluation using NPV, IRR and payback. The 2026 case is deliberately realistic: revenue is above budget, but EBITDA is below plan because of cost pressure, so the dashboard supports management discussion rather than only visualizing sales."

## Questions I would be ready to answer

### Why signed expenses?
It makes P&L subtotals additive and makes `Actual - Budget` naturally show favorable/unfavorable direction.

### Why a star schema?
It simplifies DAX, improves model performance and gives clean filter propagation.

### Why separate measures rather than calculated columns?
Measures evaluate in filter context and avoid unnecessarily increasing model size.

### How would you productionize it?
Move CSV inputs to a governed source, parameterize Power Query paths, add incremental refresh if volume requires it, implement row-level security if needed and publish via a controlled workspace/deployment process.

### What is the main business insight?
Revenue is ahead of plan, but EBITDA is below budget, so management should focus on cost containment and margin quality rather than topline alone.
