# E-commerce Delivery & Logistics Performance Analysis

A comprehensive data analytics project investigating e-commerce order fulfillment, delivery reliability, warehouse dispatch latency, regional transit variances, and customer satisfaction impacts using the Olist Brazilian E-Commerce dataset (99,441 orders from 2016 to 2018).

---

## 📌 Project Overview & Business Context

Reliable order fulfillment is critical for online retailers to preserve customer trust, minimize logistics expenditures, and prevent churn. Fulfillment failures—including warehouse processing backlogs, carrier transit delays, regional bottlenecks, and cancellations—frequently translate into low review ratings and operational overhead.

### Key Objectives
1. **Operational Visibility**: Track end-to-end lifecycle metrics: order processing latency, carrier transit duration, on-time delivery rates, cancellations, and customer review scores.
2. **KPI Accuracy**: Establish unambiguous definitions for On-Time Delivery (OTD), Delay Duration, and Cancellation Rates with strictly documented numerators and denominators.
3. **Comparative Analysis**: Identify performance disparities across fulfillment hubs, destination states/regions, weekdays, product categories, and distance bands.
4. **Customer Experience Correlation**: Statistically evaluate the link between shipment delays and 1-star customer ratings.
5. **Actionable Delivery**: Deliver an interactive KPI dashboard and operational improvement report targeting high-impact fulfillment bottlenecks.

---

## 🏗 Repository Structure

Following universal data-engineering and data-science reproducibility standards:

```text
ecommerce_logistics_analysis/
├── dashboard/
│   ├── logistics_kpi_dashboard.html     # Accessible offline interactive Executive Overview dashboard
│   ├── README_POWERBI_SETUP.md          # Power BI Desktop Star Schema & M-script setup guide
│   ├── power_query_m_scripts.m          # Power Query scripts for 5 Star Schema tables
│   └── data/
│       ├── executive_kpis_bundle.json   # Reconciled additive OLAP cube JSON
│       └── executive_kpis_bundle.js     # Offline file:// bundle for HTML dashboard
├── data/
│   ├── raw/                             # Immutable raw CSV files from source (via download_data.py)
│   ├── interim/                         # Cleaned, standardized, and SQLite-indexed tables (logistics.db)
│   └── processed/
│       ├── segment_kpis_summary.csv     # Multi-segment pre-validated KPI tables
│       └── powerbi_model/               # Generated Star Schema CSVs (via powerbi_data_model.py)
├── notebooks/
│   ├── 01_data_ingestion_and_eda.ipynb              # Week 1 data audit & EDA
│   ├── 02_segment_comparison.ipynb                  # Week 2 master segment synthesis
│   ├── 02_carrier_analysis.ipynb                    # Week 2 dispatch & transit benchmarks
│   ├── 02_regional_analysis.ipynb                   # Week 2 regional delay matrix
│   ├── 02_category_ratings.ipynb                    # Week 2 customer rating decay
│   ├── 02_temporal_analysis.ipynb                   # Week 2 temporal & weekday patterns
│   ├── 03_operational_opportunity_assessment.ipynb  # Week 3 master opportunity assessment
│   ├── 03_regional_rootcause_analysis.ipynb         # Week 3 regional root-cause deep dive
│   ├── 03_warehouse_sla_deepdive.ipynb              # Week 3 merchant SLA & 48h counterfactual
│   └── 04_executive_dashboard_and_reconciliation.ipynb # Week 4 Star Schema & 3-way reconciliation
├── src/
│   ├── __init__.py
│   ├── download_data.py                 # Automated raw data downloader (GitHub Releases)
│   ├── ingest_and_clean.py              # Modular ETL & data cleaning pipeline
│   ├── generate_eda_charts.py           # Week 1 EDA visualization generator
│   ├── kpis.py                          # Week 2 modular SQL & pandas KPI engine
│   ├── prioritize_issues.py             # Week 3 issue prioritization scoring engine
│   ├── generate_processed_kpis.py       # Week 3 processed dataset & KPI generator
│   ├── generate_week3_visualizations.py # Week 3 ROI & matrix visualizations
│   └── powerbi_data_model.py            # Week 4 Star Schema builder & SQLite reconciliation
├── reports/
│   ├── data_dictionary.md               # Data dictionary and field schemas
│   ├── data_quality_audit.md            # Audit report & exclusion rationale
│   ├── kpi_definitions.md               # Week 2 KPI mathematical definitions & governance
│   ├── week2_interim_findings.md        # Week 2 multi-segment empirical findings
│   ├── prioritized_issue_list.csv       # Week 3 scored operational bottleneck matrix
│   ├── week3_operational_recommendations.md # Week 3 formal policy recommendations
│   ├── powerbi_dax_measures.md          # Week 4 Star Schema & standardized DAX formulas
│   ├── final_operational_improvement_report.md # Week 4 Final Operational Improvement Report
│   ├── Final_Operational_Improvement_Report.pdf # Executive PDF version of Final Report
│   ├── week4_team_plan.md               # Week 4 team task division
│   ├── Week4_Team_Implementation_Guide.pdf # Week 4 PDF implementation guide
│   └── figures/                         # High-resolution generated charts and dashboard snapshots
├── .gitignore
├── README.md                            # Project documentation and guide
└── requirements.txt                     # Python dependency manifest
```

---

## 🗄 Dataset Summary & Reconciled Baseline KPIs

This project utilizes the **Olist Brazilian E-Commerce Public Dataset** (99,441 unique placed orders, Sep 2016 – Oct 2018):
* **On-Time Delivery (OTD) Rate**: **91.88%** (`88,459` on-time / `96,281` eligible delivered; `7,822` delayed)
* **Cancellation Rate**: **1.24%** (`1,234` canceled or unavailable / `99,441` placed)
* **Total Delivery Duration**: **12.57 days** mean (`10.23` days median) = **3.23 days** Warehouse Processing (`25.7%`) + **9.33 days** Carrier Transit (`74.3%`)
* **Mean Delay When Late**: **9.55 days** (Median: `5.81` days)
* **Customer Satisfaction Gap**: **4.29 ★** on-time (`6.55%` 1-star) vs. **2.57 ★** delayed (`46.14%` 1-star; **7.04×** 1-star surge)

---

## 📅 Four-Week Implementation Plan & Status

* **Week 1: Data Ingestion, Validation & Exploratory Analysis** &check; *Completed*
  * Built reproducible SQLite + pandas pipeline, audited 99,441 orders, documented 197 exclusion records, and produced foundational EDA charts (`fig1`–`fig6`).
* **Week 2: KPI Engineering & Delay Pattern Analysis** &check; *Completed*
  * Implemented modular SQL + pandas KPI engine (`src/kpis.py`), formalized metric denominators (`reports/kpi_definitions.md`), and benchmarked state, weekday, and category disparities.
* **Week 3: Deeper Analysis & Operational Opportunity Assessment** &check; *Completed*
  * Merged all root-cause deep dives (warehouse SLA compliance tiers & 48h counterfactual, RJ/BA regional corridor analysis, weekend freeze, bulky freight), scored issues (`prioritized_issue_list.csv`), and modeled a combined **+3.52 pp OTD uplift** (`91.88%` → `95.40%`).
* **Week 4: Power BI Dashboard, Reporting & Presentation** 🟡 *Lead Executive Build Completed / Team Pages Pending*
  * **Completed (Lead - Aman Shakil)**: Reconciled 5-table Star Schema builder (`src/powerbi_data_model.py`), Power Query M scripts & DAX dictionary, interactive accessible dashboard export (`dashboard/logistics_kpi_dashboard.html`), verification notebook (`04_executive_dashboard_and_reconciliation.ipynb`), and Final Operational Improvement Report (`reports/final_operational_improvement_report.md` & `.pdf`).
  * **Pending (Team Contributions)**: Page 2–4 prep notebooks (`Abhijith V`, `Akhila Nair`, `Bhagyashree`) and Executive Presentation Deck (`Adbot`).

---

## 🚀 Quickstart & Reproducibility

1. **Clone & Environment Setup**:
   ```bash
   git clone https://github.com/dog098263-ui/ecommerce-delivery-logistics-analysis.git
   cd ecommerce-delivery-logistics-analysis
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Download Raw Dataset & Run End-to-End Pipeline**:
   ```bash
   # 1. Fetch raw CSV files from GitHub Releases into data/raw/
   python3 src/download_data.py

   # 2. Ingest, audit, and clean data (creates SQLite DB and interim datasets)
   python3 src/ingest_and_clean.py

   # 3. Generate processed KPIs and Power BI Star Schema tables (with 12-check SQLite reconciliation)
   python3 src/generate_processed_kpis.py
   python3 src/powerbi_data_model.py

   # 4. Generate prioritization & charts
   python3 src/prioritize_issues.py
   python3 src/generate_eda_charts.py
   python3 src/generate_week3_visualizations.py
   ```

3. **Explore Executive Dashboard & Final Report**:
   - **Interactive Dashboard**: Open [`dashboard/logistics_kpi_dashboard.html`](dashboard/logistics_kpi_dashboard.html) in any browser (offline-ready; zero server required).
   - **Power BI Desktop Setup**: See [`dashboard/README_POWERBI_SETUP.md`](dashboard/README_POWERBI_SETUP.md) and [`reports/powerbi_dax_measures.md`](reports/powerbi_dax_measures.md).
   - **Final Report**: Read [`reports/final_operational_improvement_report.md`](reports/final_operational_improvement_report.md) or [`reports/Final_Operational_Improvement_Report.pdf`](reports/Final_Operational_Improvement_Report.pdf).
