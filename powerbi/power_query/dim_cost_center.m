let
    Source = Csv.Document(
        File.Contents(ParameterProjectPath & "\data\dimensions\dim_cost_center.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(PromoteHeaders,{
        {"CostCenterKey", Int64.Type},
        {"CostCenter", type text},
        {"CostCenterCode", type text}
    })
in
    Types
