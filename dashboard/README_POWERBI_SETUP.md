# Power BI Dashboard Setup & Accessible Export Guide
**Project 1: E-commerce Delivery & Logistics Performance Analysis**

This directory provides **both** an accessible cross-platform interactive dashboard export and full Power BI Desktop (`.pbix`) build artifacts:

1. **Accessible Interactive Executive Dashboard (macOS / Linux / Windows / Browser)**:
   * Open [`logistics_kpi_dashboard.html`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/dashboard/logistics_kpi_dashboard.html) directly in any modern browser.
   * Works completely offline (powered by `dashboard/data/executive_kpis_bundle.js`, reconciled to 12 SQLite checks in `data/interim/logistics.db`).
   * Includes interactive slicers (Date Range, Macro-Region, Destination State, Route Type, Warehouse Processing Tier), dynamic monthly volume/OTD trends, latency split breakdown, rating decay visualization, responsive sortable state table, and KPI Definitions & Data Limitations dialog.

2. **Power BI Desktop (`.pbix`) Star Schema Setup (Windows)**:
   * **Step 1 — Generate Star Schema CSVs**:
     ```bash
     python3 src/download_data.py
     python3 src/ingest_and_clean.py
     python3 src/generate_processed_kpis.py
     python3 src/powerbi_data_model.py
     ```
     This writes 5 reconciled tables into `data/processed/powerbi_model/`:
     * `Fact_Orders.csv` (99,441 rows)
     * `Dim_Date.csv` (774 rows)
     * `Dim_Customer_Location.csv` (4,310 rows)
     * `Dim_Seller_Location.csv` (3,089 rows)
     * `Dim_Product_Category.csv` (74 rows)
   * **Step 2 — Load into Power BI Desktop**:
     * Create a Power Query parameter `pProjectRoot` pointing to your cloned repo path.
     * Paste the 5 queries from [`power_query_m_scripts.m`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/dashboard/power_query_m_scripts.m) into **Blank Query -> Advanced Editor**.
   * **Step 3 — Configure Star Schema Relationships (All 1:* Single-Direction)**:
     * `Dim_Date[date_key]` $\to$ `Fact_Orders[date_key]`
     * `Dim_Customer_Location[customer_location_key]` $\to$ `Fact_Orders[customer_location_key]`
     * `Dim_Seller_Location[seller_location_key]` $\to$ `Fact_Orders[seller_location_key]`
     * `Dim_Product_Category[category_key]` $\to$ `Fact_Orders[category_key]`
   * **Step 4 — Add Standardized DAX Measures**:
     * Copy all 17 validated measures from [`reports/powerbi_dax_measures.md`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/reports/powerbi_dax_measures.md) into a dedicated `_Measures` table.
   * **Step 5 — Reconcile Totals**:
     * Verify Page 1 KPI cards match:
       * `Total_Placed_Orders` = **99,441**
       * `Total_Delivered_Orders` = **96,281**
       * `On_Time_Delivery_Rate` = **91.88%**
       * `Cancellation_Rate` = **1.24%**
       * `Avg_Delivery_Duration_Days` = **12.57**
       * `Avg_Delay_Days_Delayed_Only` = **9.55**
