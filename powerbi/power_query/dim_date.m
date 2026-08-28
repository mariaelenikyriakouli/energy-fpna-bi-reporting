let
    Source = Csv.Document(
        File.Contents(ParameterProjectPath & "\data\dimensions\dim_date.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(PromoteHeaders,{
        {"DateKey", Int64.Type},
        {"Date", type date},
        {"Year", Int64.Type},
        {"Quarter", type text},
        {"MonthNumber", Int64.Type},
        {"Month", type text},
        {"MonthShort", type text},
        {"YearMonth", type text},
        {"Day", Int64.Type}
    })
in
    Types
