let
    Source = Csv.Document(
        File.Contents(ParameterProjectPath & "\data\dimensions\dim_account.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(PromoteHeaders,{
        {"AccountCode", type text},
        {"Account", type text},
        {"PnLGroup", type text},
        {"PnLSection", type text},
        {"DisplayOrder", Int64.Type}
    })
in
    Types
