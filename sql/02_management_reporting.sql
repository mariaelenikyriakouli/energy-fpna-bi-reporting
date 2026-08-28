-- Monthly management P&L
SELECT
    f.Year,
    f.MonthNumber,
    a.PnLGroup,
    SUM(CASE WHEN f.Scenario = 'Actual' THEN f.AmountEUR ELSE 0 END) AS ActualEUR,
    SUM(CASE WHEN f.Scenario = 'Budget' THEN f.AmountEUR ELSE 0 END) AS BudgetEUR,
    SUM(CASE WHEN f.Scenario = 'Actual' THEN f.AmountEUR ELSE 0 END)
      - SUM(CASE WHEN f.Scenario = 'Budget' THEN f.AmountEUR ELSE 0 END) AS VarianceEUR
FROM FactFinancials f
JOIN DimAccount a ON a.AccountCode = f.AccountCode
GROUP BY f.Year, f.MonthNumber, a.PnLGroup
ORDER BY f.Year, f.MonthNumber, MIN(a.DisplayOrder);
