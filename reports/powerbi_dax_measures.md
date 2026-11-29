# Power BI Data Model Architecture & DAX Measures Reference
**Project 1: E-commerce Delivery & Logistics Performance Analysis**  
**Sprint Focus**: Week 4 Power BI Dashboard Implementation

---

## 🏗 1. Star Schema Data Model

The Power BI data model is structured around a central **Fact table** (`Fact_Orders`) fed by `data/processed/validated_kpi_dataset.csv`, connected to four supporting **Dimension tables**:

```text
               ┌─────────────────────────────────┐
               │            Dim_Date             │
               │  - DateKey (PK)                 │
               │  - Year, Quarter, Month, Week   │
               │  - DayOfWeek, IsWeekend         │
               └────────────────┬────────────────┘
                                │ 1
                                │
                                │ * (Active: order_purchase_timestamp)
┌───────────────────────────────▼───────────────────────────────┐
│                          Fact_Orders                          │
│  - order_id (PK)                                              │
│  - customer_id (FK)                                           │
│  - seller_id (FK)                                             │
│  - product_id (FK)                                            │
│  - order_status                                               │
│  - order_purchase_timestamp                                   │
│  - order_approved_at                                          │
│  - order_delivered_carrier_date                               │
│  - order_delivered_customer_date                              │
│  - order_estimated_delivery_date                              │
│  - total_delivery_duration_days                               │
│  - seller_handling_days                                       │
│  - carrier_transit_days                                       │
│  - delay_days                                                 │
│  - is_delayed (0/1)                                           │
│  - is_delayed_dispatch (0/1)                                  │
│  - review_score (1-5)                                         │
│  - price, freight_value                                       │
└───────▲───────────────────────▲───────────────────────▲───────┘
        │ *                     │ *                     │ *
        │                       │                       │
        │ 1                     │ 1                     │ 1
┌───────┴───────────────┐┌──────┴───────────────┐┌──────┴───────────────┐
│ Dim_Customer_Location ││  Dim_Seller_Location ││ Dim_Product_Category  │
│  - customer_state     ││  - seller_state      ││  - category_name      │
│  - customer_city      ││  - seller_city       ││  - category_group     │
│  - customer_zip       ││  - seller_zip        ││  - is_bulky_freight   │
│  - customer_macro_reg ││  - seller_macro_reg  ││  - weight_kg          │
└───────────────────────┘└──────────────────────┘└──────────────────────┘
```

---

## 📐 2. Standardized DAX Measures

### A. Delivery Volume & Reliability

```dax
// 1. Total Delivered Orders
Total_Delivered_Orders = 
CALCULATE(
    COUNTROWS(Fact_Orders),
    Fact_Orders[order_status] = "delivered",
    NOT(ISBLANK(Fact_Orders[order_delivered_customer_date]))
)

// 2. On-Time Delivered Orders
On_Time_Delivered_Orders = 
CALCULATE(
    [Total_Delivered_Orders],
    Fact_Orders[is_delayed] = 0
)

// 3. Delayed Delivered Orders
Delayed_Delivered_Orders = 
CALCULATE(
    [Total_Delivered_Orders],
    Fact_Orders[is_delayed] = 1
)

// 4. On-Time Delivery Rate (%)
On_Time_Delivery_Rate = 
DIVIDE([On_Time_Delivered_Orders], [Total_Delivered_Orders], 0) * 100

// 5. Delay Rate (%)
Delay_Rate = 
DIVIDE([Delayed_Delivered_Orders], [Total_Delivered_Orders], 0) * 100

// 6. Cancellation Rate (%)
Cancellation_Rate = 
DIVIDE(
    CALCULATE(COUNTROWS(Fact_Orders), Fact_Orders[order_status] IN {"canceled", "unavailable"}),
    COUNTROWS(Fact_Orders),
    0
) * 100
```

### B. Lifecycle Durations & Operational SLAs

```dax
// 7. Average Total Delivery Duration (Days)
Avg_Delivery_Duration_Days = 
AVERAGEX(
    FILTER(Fact_Orders, Fact_Orders[order_status] = "delivered" && NOT(ISBLANK(Fact_Orders[total_delivery_duration_days]))),
    Fact_Orders[total_delivery_duration_days]
)

// 8. Average Seller Handling Duration (Days)
Avg_Seller_Handling_Days = 
AVERAGEX(
    FILTER(Fact_Orders, NOT(ISBLANK(Fact_Orders[seller_handling_days]))),
    Fact_Orders[seller_handling_days]
)

// 9. Average Carrier Transit Duration (Days)
Avg_Carrier_Transit_Days = 
AVERAGEX(
    FILTER(Fact_Orders, NOT(ISBLANK(Fact_Orders[carrier_transit_days]))),
    Fact_Orders[carrier_transit_days]
)

// 10. Average Delay Days (Delayed Orders Only)
Avg_Delay_Days_Delayed_Only = 
CALCULATE(
    AVERAGE(Fact_Orders[delay_days]),
    Fact_Orders[is_delayed] = 1
)

// 11. Seller 48-Hour SLA Compliance Rate (%)
Seller_48h_SLA_Compliance_Rate = 
DIVIDE(
    CALCULATE([Total_Delivered_Orders], Fact_Orders[seller_handling_days] <= 2.0),
    [Total_Delivered_Orders],
    0
) * 100
```

### C. Customer Satisfaction & Review Sentiment

```dax
// 12. Average Customer Review Score
Avg_Review_Score = 
AVERAGE(Fact_Orders[review_score])

// 13. Average Review Score - On-Time Orders
Avg_Review_Score_On_Time = 
CALCULATE(
    [Avg_Review_Score],
    Fact_Orders[is_delayed] = 0
)

// 14. Average Review Score - Delayed Orders
Avg_Review_Score_Delayed = 
CALCULATE(
    [Avg_Review_Score],
    Fact_Orders[is_delayed] = 1
)

// 15. Percentage 1-Star Reviews (%)
Pct_1_Star_Reviews = 
DIVIDE(
    CALCULATE(COUNTROWS(Fact_Orders), Fact_Orders[review_score] = 1),
    COUNTROWS(FILTER(Fact_Orders, NOT(ISBLANK(Fact_Orders[review_score])))),
    0
) * 100

// 16. Delayed 1-Star Review Ratio (vs On-Time)
Delayed_1_Star_Surge_Ratio = 
DIVIDE(
    CALCULATE([Pct_1_Star_Reviews], Fact_Orders[is_delayed] = 1),
    CALCULATE([Pct_1_Star_Reviews], Fact_Orders[is_delayed] = 0),
    0
)
```

---

## 🎛 3. Standard Slicers & Page Mappings

| Page | Primary Slicers | Focus Area |
| :--- | :--- | :--- |
| **Page 1: Executive Overview** | Date Range, Customer State, Order Status | High-level organizational health & trends |
| **Page 2: Carrier & Seller SLA** | Carrier Name, Seller State, Dispatch Speed Band (&le;48h / &gt;48h) | Upstream packaging & mid-mile carrier SLA |
| **Page 3: Regional & Corridors** | Origin State, Destination State, Macro-Region | Geographic disparities & interstate transit |
| **Page 4: Customer Experience** | Product Category, Delay Severity Bracket, Review Score (1-5) | Sentiment decay & NPS risk mitigation |
