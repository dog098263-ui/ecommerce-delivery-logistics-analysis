// Power Query (M) Scripts for Power BI Desktop Star Schema Import
// Project 1: E-commerce Delivery & Logistics Performance Analysis
// Prerequisites: Run `python3 src/powerbi_data_model.py` to generate CSVs in `data/processed/powerbi_model/`
// Replace `pProjectRoot` parameter with your local absolute repository path.

// ---------------------------------------------------------------------------
// 1. Query: Fact_Orders
// ---------------------------------------------------------------------------
let
    Source = Csv.Document(
        File.Contents(pProjectRoot & "\data\processed\powerbi_model\Fact_Orders.csv"),
        [Delimiter=",", Columns=36, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"order_id", type text},
        {"customer_id", type text},
        {"date_key", Int64.Type},
        {"customer_location_key", Int64.Type},
        {"seller_location_key", Int64.Type},
        {"category_key", Int64.Type},
        {"order_status", type text},
        {"purchase_year_month", type text},
        {"order_purchase_timestamp", type datetime},
        {"order_approved_at", type datetime},
        {"order_delivered_carrier_date", type datetime},
        {"order_delivered_customer_date", type datetime},
        {"order_estimated_delivery_date", type datetime},
        {"is_delivered", Int64.Type},
        {"is_canceled", Int64.Type},
        {"is_eligible_otd", Int64.Type},
        {"has_invalid_timestamps", Int64.Type},
        {"is_on_time", Int64.Type},
        {"is_delayed", Int64.Type},
        {"is_delayed_dispatch", Int64.Type},
        {"is_interstate", Int64.Type},
        {"customer_state", type text},
        {"customer_macro_region", type text},
        {"seller_state", type text},
        {"primary_category", type text},
        {"processing_tier", type text},
        {"delay_severity_bucket", type text},
        {"order_processing_time_days", type number},
        {"carrier_transit_time_days", type number},
        {"total_delivery_duration_days", type number},
        {"promised_delivery_duration_days", type number},
        {"delay_days", type number},
        {"order_item_count", Int64.Type},
        {"total_order_value", type number},
        {"total_freight_value", type number},
        {"review_score", type number}
    })
in
    ChangedTypes

// ---------------------------------------------------------------------------
// 2. Query: Dim_Date
// ---------------------------------------------------------------------------
let
    Source = Csv.Document(
        File.Contents(pProjectRoot & "\data\processed\powerbi_model\Dim_Date.csv"),
        [Delimiter=",", Columns=10, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"date_key", Int64.Type},
        {"calendar_date", type date},
        {"year", Int64.Type},
        {"quarter", type text},
        {"year_month", type text},
        {"month_num", Int64.Type},
        {"month_name", type text},
        {"day_of_week", type text},
        {"weekday_num", Int64.Type},
        {"is_weekend", Int64.Type}
    })
in
    ChangedTypes

// ---------------------------------------------------------------------------
// 3. Query: Dim_Customer_Location
// ---------------------------------------------------------------------------
let
    Source = Csv.Document(
        File.Contents(pProjectRoot & "\data\processed\powerbi_model\Dim_Customer_Location.csv"),
        [Delimiter=",", Columns=4, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"customer_location_key", Int64.Type},
        {"customer_state", type text},
        {"customer_city", type text},
        {"customer_macro_region", type text}
    })
in
    ChangedTypes

// ---------------------------------------------------------------------------
// 4. Query: Dim_Seller_Location
// ---------------------------------------------------------------------------
let
    Source = Csv.Document(
        File.Contents(pProjectRoot & "\data\processed\powerbi_model\Dim_Seller_Location.csv"),
        [Delimiter=",", Columns=5, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"seller_location_key", Int64.Type},
        {"seller_id", type text},
        {"seller_state", type text},
        {"seller_city", type text},
        {"seller_macro_region", type text}
    })
in
    ChangedTypes

// ---------------------------------------------------------------------------
// 5. Query: Dim_Product_Category
// ---------------------------------------------------------------------------
let
    Source = Csv.Document(
        File.Contents(pProjectRoot & "\data\processed\powerbi_model\Dim_Product_Category.csv"),
        [Delimiter=",", Columns=3, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"category_key", Int64.Type},
        {"primary_category", type text},
        {"is_bulky_freight", Int64.Type}
    })
in
    ChangedTypes
