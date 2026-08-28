let
    Source = Csv.Document(
        File.Contents(ParameterProjectPath & "\data\dimensions\dim_business_unit.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(PromoteHeaders,{
        {"BusinessUnitKey", Int64.Type},
        {"BusinessUnit", type text},
        {"BUCode", type text},
        {"Weight", type number}
    })
in
    Types
