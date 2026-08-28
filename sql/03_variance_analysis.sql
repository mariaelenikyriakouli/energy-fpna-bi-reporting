-- 2026 YTD account variance, worst adverse variances first
SELECT
    a.Account,
    SUM(CASE WHEN f.Scenario = 'Actual' THEN f.AmountEUR ELSE 0 END) AS ActualEUR,
    SUM(CASE WHEN f.Scenario = 'Budget' THEN f.AmountEUR ELSE 0 END) AS BudgetEUR,
    SUM(CASE WHEN f.Scenario = 'Actual' THEN f.AmountEUR ELSE 0 END)
      - SUM(CASE WHEN f.Scenario = 'Budget' THEN f.AmountEUR ELSE 0 END) AS VarianceEUR
FROM FactFinancials f
JOIN DimAccount a ON a.AccountCode = f.AccountCode
WHERE f.Year = 2026
  AND f.MonthNumber <= 7
GROUP BY a.Account
ORDER BY VarianceEUR ASC;
