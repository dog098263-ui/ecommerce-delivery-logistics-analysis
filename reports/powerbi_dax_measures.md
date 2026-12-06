# Power BI Data Model Architecture & DAX Measures Reference
**Project 1: E-commerce Delivery & Logistics Performance Analysis**  
**Sprint Focus**: Week 4 Power BI Dashboard Implementation (Validated against `src/powerbi_data_model.py`)

> **Important Schema Note (Olist Dataset Limitation)**: The public Olist Brazilian E-Commerce dataset does **not** include an explicit third-party carrier identifier (`carrier_id` / `carrier_name`). Therefore, mid-mile/last-mile dispatch & transit performance is modeled through `Dim_Seller_Location` (`seller_id`, `seller_state`, `seller_city`), `order_processing_time_days`, `carrier_transit_time_days`, and origin-to-destination interstate corridors rather than fabricated carrier labels.

---

## 🏗 1. Star Schema Data Model (`data/processed/powerbi_model/`)

Generated deterministically by [`src/powerbi_data_model.py`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/src/powerbi_data_model.py) from `data/processed/validated_kpi_dataset.csv` and reconciled against `data/interim/logistics.db` (12 SQLite checks passed):

```text
               ┌─────────────────────────────────┐
               │            Dim_Date             │  (774 rows)
               │  - date_key (PK, YYYYMMDD)      │
               │  - calendar_date, year, quarter │
               │  - year_month, month_name       │
               │  - day_of_week, is_weekend      │
               └────────────────┬────────────────┘
                                │ 1
                                │
                                │ * (Active: Fact_Orders[date_key])
┌───────────────────────────────▼───────────────────────────────┐
│                          Fact_Orders                          │  (99,441 rows)
│  - order_id (PK), customer_id                                 │
│  - date_key (FK), customer_location_key (FK)                  │
│  - seller_location_key (FK), category_key (FK)                │
│  - order_status, purchase_year_month                          │
│  - is_delivered (0/1), is_canceled (0/1)                      │
│  - is_eligible_otd (0/1), has_invalid_timestamps (0/1)        │
│  - is_on_time (0/1), is_delayed (0/1), is_delayed_dispatch    │
│  - is_interstate (0/1), processing_tier, delay_severity_bucket│
│  - order_processing_time_days, carrier_transit_time_days      │
│  - total_delivery_duration_days, promised_delivery_duration   │
│  - delay_days, order_item_count, total_order_value            │
│  - total_freight_value, review_score (1-5)                    │
└───────▲───────────────────────▲───────────────────────▲───────┘
        │ *                     │ *                     │ *
        │                       │                       │
        │ 1                     │ 1                     │ 1
┌───────┴───────────────┐┌──────┴───────────────┐┌──────┴───────────────┐
│ Dim_Customer_Location ││  Dim_Seller_Location ││ Dim_Product_Category │
│  (4,310 rows)         ││  (3,089 rows)        ││  (74 rows)           │
│  - customer_loc_key   ││  - seller_loc_key    ││  - category_key (PK) │
│  - customer_state     ││  - seller_id         ││  - primary_category  │
│  - customer_city      ││  - seller_state      ││  - is_bulky_freight  │
│  - customer_macro_reg ││  - seller_city       │└──────────────────────┘
└───────────────────────┘│  - seller_macro_reg  │
                         └──────────────────────┘
```

---

## 📐 2. Standardized DAX Measures (Exact Column Alignment)

### A. Delivery Volume & Reliability

```dax
// 1. Total Placed Orders (Baseline: 99,441)
Total_Placed_Orders = 
DISTINCTCOUNT(Fact_Orders[order_id])

// 2. Total Eligible Delivered Orders (Baseline: 96,281 — excludes 197 anomalous/missing records)
Total_Delivered_Orders = 
CALCULATE(
    COUNTROWS(Fact_Orders),
    Fact_Orders[is_eligible_otd] = 1
)

// 3. On-Time Delivered Orders (Baseline: 88,459)
On_Time_Delivered_Orders = 
CALCULATE(
    COUNTROWS(Fact_Orders),
    Fact_Orders[is_eligible_otd] = 1,
    Fact_Orders[is_on_time] = 1
)

// 4. Delayed Delivered Orders (Baseline: 7,822)
Delayed_Delivered_Orders = 
CALCULATE(
    COUNTROWS(Fact_Orders),
    Fact_Orders[is_eligible_otd] = 1,
    Fact_Orders[is_delayed] = 1
)

// 5. On-Time Delivery Rate % (Baseline: 91.88%)
On_Time_Delivery_Rate = 
DIVIDE([On_Time_Delivered_Orders], [Total_Delivered_Orders], 0) * 100

// 6. Delay Rate % (Baseline: 8.12%)
Delay_Rate = 
DIVIDE([Delayed_Delivered_Orders], [Total_Delivered_Orders], 0) * 100

// 7. Cancellation Rate % (Baseline: 1.24% — 1,234 / 99,441)
Cancellation_Rate = 
DIVIDE(
    CALCULATE(COUNTROWS(Fact_Orders), Fact_Orders[is_canceled] = 1),
    [Total_Placed_Orders],
    0
) * 100
```

### B. Lifecycle Durations & Operational SLAs

```dax
// 8. Average Total Delivery Duration (Baseline: 12.57 Days)
Avg_Delivery_Duration_Days = 
CALCULATE(
    AVERAGE(Fact_Orders[total_delivery_duration_days]),
    Fact_Orders[is_eligible_otd] = 1
)

// 9. Average Order Processing Time / Warehouse Handling (Baseline: 3.23 Days, 25.7%)
Avg_Order_Processing_Days = 
CALCULATE(
    AVERAGE(Fact_Orders[order_processing_time_days]),
    Fact_Orders[is_eligible_otd] = 1
)

// 10. Average Carrier Transit Duration (Baseline: 9.33 Days, 74.3%)
Avg_Carrier_Transit_Days = 
CALCULATE(
    AVERAGE(Fact_Orders[carrier_transit_time_days]),
    Fact_Orders[is_eligible_otd] = 1
)

// 11. Average Delay Days (Delayed Orders Only — Baseline: 9.55 Days)
Avg_Delay_Days_Delayed_Only = 
CALCULATE(
    AVERAGE(Fact_Orders[delay_days]),
    Fact_Orders[is_eligible_otd] = 1,
    Fact_Orders[is_delayed] = 1
)

// 12. Seller 48-Hour SLA Compliance Rate % (Baseline: 44.65% Fast <= 2 Days)
Seller_48h_SLA_Compliance_Rate = 
DIVIDE(
    CALCULATE(
        COUNTROWS(Fact_Orders),
        Fact_Orders[is_eligible_otd] = 1,
        Fact_Orders[order_processing_time_days] <= 2.0
    ),
    [Total_Delivered_Orders],
    0
) * 100
```

### C. Customer Satisfaction & Review Sentiment

```dax
// 13. Average Customer Review Score (Overall Eligible: 4.16)
Avg_Review_Score = 
CALCULATE(
    AVERAGE(Fact_Orders[review_score]),
    Fact_Orders[is_eligible_otd] = 1
)

// 14. Average Review Score - On-Time Orders (Baseline: 4.29)
Avg_Review_Score_On_Time = 
CALCULATE(
    AVERAGE(Fact_Orders[review_score]),
    Fact_Orders[is_eligible_otd] = 1,
    Fact_Orders[is_on_time] = 1
)

// 15. Average Review Score - Delayed Orders (Baseline: 2.57)
Avg_Review_Score_Delayed = 
CALCULATE(
    AVERAGE(Fact_Orders[review_score]),
    Fact_Orders[is_eligible_otd] = 1,
    Fact_Orders[is_delayed] = 1
)

// 16. Percentage 1-Star Reviews % (On-Time: 6.55% | Delayed: 46.14%)
Pct_1_Star_Reviews = 
DIVIDE(
    CALCULATE(
        COUNTROWS(Fact_Orders),
        Fact_Orders[is_eligible_otd] = 1,
        Fact_Orders[review_score] <= 1.5,
        NOT(ISBLANK(Fact_Orders[review_score]))
    ),
    CALCULATE(
        COUNTROWS(Fact_Orders),
        Fact_Orders[is_eligible_otd] = 1,
        NOT(ISBLANK(Fact_Orders[review_score]))
    ),
    0
) * 100

// 17. Delayed 1-Star Review Surge Multiplier (Baseline: 7.04x)
Delayed_1_Star_Surge_Ratio = 
DIVIDE(
    CALCULATE([Pct_1_Star_Reviews], Fact_Orders[is_delayed] = 1),
    CALCULATE([Pct_1_Star_Reviews], Fact_Orders[is_on_time] = 1),
    0
)
```

---

## 🎛 3. Standard Slicers & Page Mappings

| Page | Primary Slicers | Focus Area |
| :--- | :--- | :--- |
| **Page 1: Executive Overview** | `Dim_Date[year_month]`, `Dim_Customer_Location[customer_state]`, `Fact_Orders[is_interstate]`, `Fact_Orders[order_status]` | Organizational baseline, historical inflection points (Nov 2017 / Feb–Mar 2018), and latency split |
| **Page 2: Seller & Dispatch SLA** | `Dim_Seller_Location[seller_state]`, `Fact_Orders[processing_tier]`, `Fact_Orders[is_delayed_dispatch]` | Merchant dispatch SLA compliance ($\le 48\text{h}$ vs $>96\text{h}$) & fulfillment tiers |
| **Page 3: Regional & Corridors** | `Dim_Seller_Location[seller_state]`, `Dim_Customer_Location[customer_state]`, `Dim_Customer_Location[customer_macro_region]` | RJ congestion, Northeast long-haul transit disparities, and interstate vs intrastate comparison |
| **Page 4: Customer Experience** | `Dim_Product_Category[primary_category]`, `Dim_Product_Category[is_bulky_freight]`, `Fact_Orders[delay_severity_bucket]` | Review score decay curve, 1-star surge multiplier ($7.04\times$), and bulky freight impact |
