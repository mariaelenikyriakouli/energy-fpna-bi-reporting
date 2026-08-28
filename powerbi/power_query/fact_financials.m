let
    Source = Csv.Document(
        File.Contents(ParameterProjectPath & "\data\raw\fact_financials.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(PromoteHeaders,{
        {"TransactionID", type text},
        {"DateKey", Int64.Type},
        {"Date", type date},
        {"Year", Int64.Type},
        {"MonthNumber", Int64.Type},
        {"Month", type text},
        {"Scenario", type text},
        {"Company", type text},
        {"BusinessUnitKey", Int64.Type},
        {"RegionKey", Int64.Type},
        {"CostCenterKey", Int64.Type},
        {"AccountCode", type text},
        {"AmountEUR", Currency.Type},
        {"VolumeMWh", type number},
        {"PriceEURPerMWh", Currency.Type}
    }),
    RemoveErrors = Table.RemoveRowsWithErrors(Types, {"AmountEUR"}),
    FilterValidScenario = Table.SelectRows(RemoveErrors, each List.Contains({"Actual","Budget","Forecast"}, [Scenario]))
in
    FilterValidScenario
