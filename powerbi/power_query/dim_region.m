let
    Source = Csv.Document(
        File.Contents(ParameterProjectPath & "\data\dimensions\dim_region.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromoteHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(PromoteHeaders,{
        {"RegionKey", Int64.Type},
        {"Region", type text},
        {"Weight", type number}
    })
in
    Types
