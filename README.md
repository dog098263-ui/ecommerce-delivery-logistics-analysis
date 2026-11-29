# E-commerce Delivery & Logistics Performance Analysis

A comprehensive data analytics project investigating e-commerce order fulfillment, delivery reliability, warehouse dispatch latency, regional transit variances, and customer satisfaction impacts using the Olist Brazilian E-Commerce dataset (~100k orders from 2016 to 2018).

---

## 📌 Project Overview & Business Context

Reliable order fulfillment is critical for online retailers to preserve customer trust, minimize logistics expenditures, and prevent churn. Fulfillment failures—including warehouse processing backlogs, carrier transit delays, regional bottlenecks, and cancellations—frequently translate into low review ratings and operational overhead.

### Key Objectives
1. **Operational Visibility**: Track end-to-end lifecycle metrics: order processing latency, carrier transit duration, on-time delivery rates, cancellations, and customer review scores.
2. **KPI Accuracy**: Establish unambiguous definitions for On-Time Delivery (OTD), Delay Duration, and Cancellation Rates with strictly documented numerators and denominators.
3. **Comparative Analysis**: Identify performance disparities across carriers, destination states/regions, weekdays, product categories, and distance bands.
4. **Customer Experience Correlation**: Statistically evaluate the link between shipment delays and 1-star customer ratings.
5. **Actionable Delivery**: Deliver an executive dashboard and operational recommendations targeting high-impact fulfillment bottlenecks.

---

## 🏗 Repository Structure

Following universal data-engineering and data-science reproducibility standards:

```text
ecommerce_logistics_analysis/
├── data/
│   ├── raw/                # Immutable raw CSV files from source (via download_data.py)
│   ├── interim/            # Cleaned, standardized, and SQLite-indexed tables (logistics.db)
│   └── processed/          # Analytical datasets & KPI summaries (segment_kpis_summary.csv)
├── notebooks/
│   ├── 01_data_ingestion_and_eda.ipynb              # Week 1 data audit & EDA
│   ├── 02_segment_comparison.ipynb                  # Week 2 master segment synthesis
│   ├── 02_carrier_analysis.ipynb                    # Week 2 carrier transit benchmarks
│   ├── 02_regional_analysis.ipynb                   # Week 2 regional delay matrix
│   ├── 02_category_ratings.ipynb                    # Week 2 customer rating decay
│   ├── 02_temporal_analysis.ipynb                   # Week 2 temporal & weekday patterns
│   ├── 03_operational_opportunity_assessment.ipynb  # Week 3 master opportunity assessment
│   └── 03_regional_rootcause_analysis.ipynb         # Week 3 regional root-cause deep dive
├── src/
│   ├── __init__.py
│   ├── download_data.py            # Automated raw data downloader (GitHub Releases)
│   ├── ingest_and_clean.py         # Modular ETL & data cleaning pipeline
│   ├── generate_eda_charts.py      # Week 1 EDA visualization generator
│   ├── kpis.py                     # Week 2 modular SQL & pandas KPI engine
│   ├── prioritize_issues.py        # Week 3 issue prioritization scoring engine
│   ├── generate_processed_kpis.py  # Week 3 processed dataset & KPI generator
│   └── generate_week3_visualizations.py # Week 3 ROI & matrix visualizations
├── reports/
│   ├── data_dictionary.md          # Data dictionary and field schemas
│   ├── data_quality_audit.md       # Audit report & exclusion rationale
│   ├── kpi_definitions.md          # Week 2 KPI mathematical definitions & governance
│   ├── week2_interim_findings.md   # Week 2 multi-segment empirical findings
│   ├── week2_team_plan.md          # Week 2 team task division
│   ├── Week2_Team_Implementation_Guide.pdf # Week 2 PDF implementation guide
│   ├── prioritized_issue_list.csv  # Week 3 scored operational bottleneck matrix
│   ├── week3_operational_recommendations.md # Week 3 formal policy recommendations
│   ├── week3_team_plan.md          # Week 3 team task division
│   ├── Week3_Team_Implementation_Guide.pdf # Week 3 PDF implementation guide
│   ├── week4_team_plan.md          # Week 4 team task division (Current)
│   ├── Week4_Team_Implementation_Guide.pdf # Week 4 PDF implementation guide
│   └── figures/                    # High-resolution generated charts and diagrams
├── .gitignore
├── README.md                       # Project documentation and guide
└── requirements.txt                # Python dependency manifest
```

---

## 🗄 Dataset Summary

This project utilizes the **Olist Brazilian E-Commerce Public Dataset**, covering 99,441 unique orders from September 2016 to October 2018 across Brazil:
* `olist_orders_dataset.csv`: Order status and 5 lifecycle timestamps (purchase, approval, carrier dispatch, customer delivery, estimated delivery).
* `olist_order_items_dataset.csv`: Item-level pricing, freight values, seller IDs, and shipping deadlines.
* `olist_order_reviews_dataset.csv`: Customer review scores (1 to 5) and timestamps.
* `olist_customers_dataset.csv`: Customer location (city, state, zip code).
* `olist_sellers_dataset.csv`: Seller/dispatch location (city, state, zip code).
* `olist_products_dataset.csv` & `product_category_name_translation.csv`: Product dimensions, weight, and English category names.
* `olist_geolocation_dataset.csv`: Lat/long coordinates by zip prefix.

---

## 📅 Four-Week Implementation Plan & Status

* **Week 1: Data Ingestion, Validation & Exploratory Analysis** &check; *Completed*
  * Established reproducible folder hierarchy and SQLite pipeline (`data/interim/logistics.db`).
  * Ingested and audited 99,441 raw orders, documenting timestamp anomalies and exclusions.
  * Delivered data dictionary, data quality audit report, and foundational EDA visual figures (`fig1`–`fig6`).

* **Week 2: KPI Engineering & Delay Pattern Analysis** &check; *Completed*
  * Formalized mathematical definitions and governance for OTD%, Cancellation Rate, and Latency splits.
  * Built modular KPI engine (`src/kpis.py`) analyzing 96,281 delivered orders.
  * Discovered customer review decay (4.29★ on-time down to 2.57★ delayed, with a 7.04× surge in 1-star reviews).
  * Isolated major regional bottlenecks (Rio de Janeiro at 13.33% delay rate) and weekend packaging delays.

* **Week 3: Deeper Analysis & Operational Opportunity Assessment** &check; *Completed*
  * Developed multi-factor issue prioritization scoring model (`src/prioritize_issues.py`).
  * Exported ranked bottleneck matrix (`reports/prioritized_issue_list.csv`).
  * Simulated ROI for 4 operational policy interventions (48h Seller SLA, RJ Micro-Hub, Friday Cutoff, Bulky Buffering), projecting a **+3.52% OTD uplift** (~3,380 saved orders annually).

* **Week 4: Power BI Dashboard, Reporting & Presentation** 🚀 *In Progress*
  * **Interactive Power BI Dashboard**: 4-page operational analytics suite (Executive Overview, Carrier & Warehouse SLA Diagnostics, Regional Corridors, Customer Experience & Rating Decay).
  * **Final Operational Improvement Report**: Comprehensive executive report synthesizing findings and long-term governance.
  * **Executive Presentation Deck**: 9-slide deck detailing problem statement, methodology, findings, and strategic ROI.

---

## 👥 Week 4 Team Work Division

| Member | GitHub Username | Role & Assigned Investigation | Feature Branch | Primary Deliverables |
| :--- | :--- | :--- | :--- | :--- |
| **Aman Shakil (Lead)** | `dog098263-ui` | Dashboard Architecture, Page 1 & Final Report | `feature/aman-dashboard-executive-and-final-report` | `reports/final_operational_improvement_report.md`<br>`reports/powerbi_dax_measures.md`<br>Master Data Model & Release |
| **Abhijith V** | `Me-Abhijith-V` | Carrier & Warehouse SLA Diagnostics (Page 2) | `feature/abhijith-carrier-sla-dashboard` | `notebooks/04_carrier_sla_dashboard_prep.ipynb`<br>`reports/powerbi_carrier_sla_spec.md`<br>Carrier SLA Visuals |
| **Akhila Nair** | `akhila-nair2005` | Regional Logistics & Geographic Corridors (Page 3) | `feature/akhila-regional-logistics-dashboard` | `notebooks/04_regional_dashboard_prep.ipynb`<br>`reports/powerbi_regional_spec.md`<br>State Heatmap & Corridors |
| **Bhagyashree** | `Bhagyashree-2004` | Customer Experience & Rating Decay (Page 4) | `feature/bhagyashree-cx-ratings-dashboard` | `notebooks/04_cx_ratings_dashboard_prep.ipynb`<br>`reports/powerbi_cx_ratings_spec.md`<br>Rating Decay Step Curve |
| **Adbot** | `adbot-47` | Temporal Backlog & Final Slide Deck | `feature/adbot-seasonality-and-presentation` | `notebooks/04_seasonality_and_backlog_prep.ipynb`<br>`reports/final_presentation_deck.md`<br>Backlog & Surge Visuals |

---

## 🚀 Quickstart & Setup

1. **Clone & Environment Setup**:
   ```bash
   git clone https://github.com/dog098263-ui/ecommerce-delivery-logistics-analysis.git
   cd ecommerce-delivery-logistics-analysis
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Download Raw Dataset**:
   Raw CSV files (~120MB uncompressed) are excluded from git to prevent repository bloat. Automatically download and extract them into `data/raw/` with:
   ```bash
   python3 src/download_data.py
   ```
   *(Alternatively, download `olist_dataset.zip` manually from [GitHub Releases](https://github.com/dog098263-ui/ecommerce-delivery-logistics-analysis/releases/tag/v1.0.0-data) and unzip into `data/raw/`)*.

3. **Run Pipeline & Generate Processed KPIs**:
   ```bash
   # 1. Ingest, audit, and clean data (creates SQLite DB and interim datasets)
   python3 src/ingest_and_clean.py

   # 2. Generate processed KPI dataset for Power BI
   python3 src/generate_processed_kpis.py

   # 3. Generate Week 1 & Week 3 visualizations
   python3 src/generate_eda_charts.py
   python3 src/generate_week3_visualizations.py
   ```

4. **Explore Notebooks & Reports**:
   - Master Opportunity Assessment: `notebooks/03_operational_opportunity_assessment.ipynb`
   - Week 4 Team Implementation Guide: `reports/Week4_Team_Implementation_Guide.pdf`
   - Operational Recommendations: `reports/week3_operational_recommendations.md`
