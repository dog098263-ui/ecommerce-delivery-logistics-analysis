# Final Operational Improvement Report: E-Commerce Delivery & Logistics Performance Analysis
**Project 1: Final Capstone Deliverable (Weeks 1–4)**  
**Dataset**: Olist Brazilian E-Commerce Public Dataset (Sep 2016 – Oct 2018)  
**Lead Analyst**: Aman Shakil (`dog098263-ui`)  
**Contributors**: Abhijith V (`Me-Abhijith-V`), Akhila Nair (`akhila-nair2005`), Bhagyashree (`Bhagyashree-2004`), Adbot (`adbot-47`)  
**Verification Status**: 100% Cross-Reconciled across SQLite (`data/interim/logistics.db`), Pandas (`src/kpis.py`), Star Schema (`src/powerbi_data_model.py`), and Interactive Dashboard

---

## 1. Executive Summary

Online marketplace trust hinges on predictable order-to-doorstep fulfillment. Across **99,441 placed orders** in the Olist Brazilian E-Commerce dataset, the platform achieves a baseline **91.88% On-Time Delivery (OTD) rate** across **96,281 eligible delivered orders** (`88,459` on-time vs. `7,822` delayed) and a **1.24% cancellation/unavailability rate** (`1,234` orders). While headline reliability appears healthy, **7,822 late deliveries** impose a severe customer experience penalty: delayed shipments suffer an average of **9.55 days past the promised date**, driving mean review scores down by **1.73 stars** (**4.29 ★** on-time vs. **2.57 ★** delayed) and triggering a **7.04× surge in 1-star reviews** (`6.55%` vs. `46.14%`).

Decomposing the **12.57-day mean delivery duration** reveals that **25.7% (`3.23 days`)** is consumed inside seller/warehouse dispatch processing before carrier handoff, while **74.3% (`9.33 days`)** occurs during carrier transit. Root-cause prioritization (`src/prioritize_issues.py`) isolates three dominant, actionable operational bottlenecks accounting for the majority of avoidable delays:
1. **Chronic Merchant Dispatch SLA Breaches (`ISSUE-03`, Priority Score `405.59`)**: **24,990 eligible orders (`25.96%`)** require $>4.0$ days just to leave seller warehouses, suffering an **85.93% OTD rate** (vs. **94.88%** for fast $\le 48\text{h}$ dispatchers) and risking **BRL 580,679** in delayed GMV.
2. **Rio de Janeiro Interstate & Last-Mile Congestion (`ISSUE-01`, Priority Score `254.63`)**: Despite geographic proximity to São Paulo, RJ accounts for **1,664 late orders (`21.3%` of all delays nationwide)** with an **86.50% OTD rate (`13.50%` delayed)** and **12.85 days** mean delay when late.
3. **Weekend Packaging & Dispatch Freeze (`ISSUE-02`, Priority Score `203.72`)**: Orders placed on Friday (`4.21 days` avg processing) and Saturday (`3.87 days`) wait significantly longer for carrier pickup than Monday checkouts (`2.72 days`), accumulating **1,956 late deliveries** across **24,193 weekend orders**.

Coordinated execution of four targeted interventions—a **48-hour seller dispatch SLA**, **SP→RJ secondary carrier / cross-docking pilot**, **Friday 2:00 PM dispatch cutoff with Saturday morning sweeps**, and **dynamic checkout promise buffering for bulky freight**—projects a modeled **+3.52 percentage-point OTD uplift (from `91.88%` to `95.40%`)**, avoiding approximately **3,380 late deliveries** annually while shielding marketplace NPS.

---

## 2. Dataset Provenance, Architecture & Data Quality Governance

### 2.1 Source Schema & Grain Normalization
The pipeline ingests nine raw relational CSV tables (`data/raw/`) into a normalized SQLite warehouse (`data/interim/logistics.db`) via [`src/ingest_and_clean.py`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/src/ingest_and_clean.py), transforms them into [`data/processed/validated_kpi_dataset.csv`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/src/generate_processed_kpis.py), and exports a 5-table Power BI Star Schema via [`src/powerbi_data_model.py`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/src/powerbi_data_model.py):
* **Order-Level Grain Enforcement**: The `orders` table contains **99,441 unique `order_id`s** (`0` duplicates). Because `order_items` (`112,650` rows; `9,803` multi-item orders) and `order_reviews` (`99,224` rows; `551` multi-review orders) operate at finer grains, item pricing/freight (`SUM`) and reviews (`AVG`/`MIN`) are pre-aggregated to `order_id` grain prior to joining—guaranteeing distinct order counts and durations are never inflated.
* **Star Schema Model**: `Fact_Orders` (`99,441` rows) joins `1:*` to `Dim_Date` (`774` rows), `Dim_Customer_Location` (`4,310` city/state rows mapped to 5 IBGE macro-regions), `Dim_Seller_Location` (`3,089` hubs), and `Dim_Product_Category` (`74` categories).

### 2.2 Exclusion Rules & Record Audit
Per universal analytical governance standards, **no raw records are deleted**. Instead, anomaly flags isolate unverified rows:
* **Delivered vs. Eligible Population (`96,478` vs. `96,281`)**: Exactly **197 records** among delivered/outcome rows are excluded from duration averages and OTD% via `is_eligible_otd = 1`:
  * **165 orders** where `order_delivered_carrier_date < order_purchase_timestamp` (retroactive/timezone scan glitches).
  * **23 orders** where `order_delivered_customer_date < order_delivered_carrier_date` (impossible negative transit).
  * **8 orders** marked `delivered` with `NULL` `order_delivered_customer_date`.
  * Remaining status/carrier timestamp edge anomalies (`6` canceled-after-delivery records excluded from OTD eligibility).
* **Small-Sample Guardrail**: Comparative rankings enforce $N \ge 20$ ($N \ge 100$ for product categories) so low-volume states (`AP`, `AC`, `RR`) or boutique sellers do not skew percentile comparisons.

---

## 3. Standardized KPI Definitions & Cross-Source Reconciliation

Every metric on Page 1 of [`dashboard/logistics_kpi_dashboard.html`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/dashboard/logistics_kpi_dashboard.html) and in [`reports/powerbi_dax_measures.md`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/reports/powerbi_dax_measures.md) is reconciled with **0.00 drift** across SQLite, Pandas, `Fact_Orders.csv`, and the OLAP JSON bundle:

| KPI Name | Mathematical Formula (Denominator Rule) | Reconciled Value | Median / Dispersion |
| :--- | :--- | :---: | :--- |
| **Total Placed Orders** | Distinct `order_id`s across all statuses | **99,441** | Sep 2016 – Oct 2018 |
| **Eligible Delivered Orders** | `is_eligible_otd = 1` (valid delivered timestamps) | **96,281** | 96.82% of placed |
| **On-Time Delivery (OTD) Rate** | `is_on_time = 1` (`88,459`) ÷ `is_eligible_otd = 1` (`96,281`) | **91.88%** | 8.12% delayed (`7,822`) |
| **Cancellation Rate** | Status $\in \{\text{canceled}, \text{unavailable}\}$ (`1,234`) ÷ Placed (`99,441`) | **1.24%** | `625` canceled + `609` unavailable |
| **Order Processing Time** | Mean($t_{\text{carrier\_dispatch}} - t_{\text{purchase}}$) for eligible orders | **3.23 days** | Median: 2.20d (**25.7%** of total) |
| **Carrier Transit Time** | Mean($t_{\text{customer\_delivery}} - t_{\text{carrier\_dispatch}}$) for eligible orders | **9.33 days** | Median: 7.10d (**74.3%** of total) |
| **Total Delivery Duration** | Mean($t_{\text{customer\_delivery}} - t_{\text{purchase}}$) for eligible orders | **12.57 days** | Median: 10.23d; P95: 29.29d |
| **Average Delay (When Late)** | Mean($t_{\text{actual}} - t_{\text{estimated}}$) across `7,822` late orders | **9.55 days** | Median: 5.81 days late |
| **Satisfaction Gap ($\Delta$)** | Avg Review On-Time (`4.29 ★`) vs. Delayed (`2.57 ★`) | **−1.73 stars** | 1★ incidence: `6.55%` vs `46.14%` (**7.04×**) |

---

## 4. Key Analytical Findings Across Weeks 1–4

### 4.1 Historical Reliability & System Shocks (2017–2018)
Tracking monthly volume against OTD% (`reports/figures/fig9_monthly_otd_and_latency_trend.png`) reveals that platform reliability remained stable above **94%** throughout early–mid 2017 before two acute carrier/volume shocks degraded performance:
1. **Black Friday Surge (`2017-11`)**: Volume jumped **+62.8% MoM** (`4,478` to `7,288` eligible orders), depressing OTD rate from `94.71%` down to **85.69%**.
2. **Early-2018 Network Disruption (`2018-02` to `2018-03`)**: Despite lower volume than November (`6,555` and `7,003` eligible orders), mean total delivery duration climbed to **16.95 days** (Feb) and **16.30 days** (Mar), and OTD dropped to **84.01%** in February and **78.64%** in March 2018—recovering only after April–June 2018 (**98.64%** OTD in June).

![Monthly Order Volume, OTD Rate, and Latency Decomposition](figures/fig9_monthly_otd_and_latency_trend.png)

### 4.2 Warehouse Processing Lags & Seller SLA Compliance
Deep-dive evaluation (`notebooks/03_warehouse_sla_deepdive.ipynb`, PR #14) shows upstream merchant dispatch discipline strongly stratifies delivery outcomes:
* **Processing Speed Tiers (`N = 96,281`)**:
  * **Fast ($\le 2$ days)**: `42,990` orders (`44.65%`) achieve **94.88% OTD**, `9.97d` total delivery, and `4.27 ★` rating.
  * **Moderate ($2\text{--}4$ days)**: `28,301` orders (`29.39%`) achieve **92.56% OTD**, `12.48d` total delivery, and `4.18 ★` rating.
  * **Chronic Lag ($> 4$ days)**: `24,990` orders (`25.96%`) average `7.31 days` in packaging alone, dropping to **85.93% OTD** (**−8.95 pp** vs. Fast), inflating total wait time by **+71.8%** (`17.13d`), and depressing ratings to `3.93 ★`.
* **`shipping_limit_date` Deadline Breaches**: Among eligible delivered orders, **8,707 breached seller deadlines** show a **24.44% delay rate** vs. **6.50%** for compliant dispatches (**3.76×** higher delay incidence). However, **75.56%** of breached dispatches still arrive on time because checkout promise buffers absorb part of the lag—demonstrating correlation rather than deterministic causation.
* **Top 50 Hub Concentration**: High throughput does not prevent speed: the #1 merchant hub (`6560211a...`, `1,838` dispatches) achieved **99.40%** SLA compliance, whereas **3 Low-Compliance hubs (`<75%` SLA)** pull down segment reliability (`68.54%` to `73.51%`). A 48-hour counterfactual simulation across the bottom 10 hubs (`5,843` valid records) raised SLA compliance from **79.12%** to **99.98%** (**+20.86 pp**).

### 4.3 Regional Corridors & Last-Mile Bottlenecks
Geospatial analysis (`notebooks/03_regional_rootcause_analysis.ipynb`) isolates two distinct geographic failure modes:
* **Intrastate vs. Interstate Penalty**: Intrastate orders (`n = 34,639`) achieve **93.93% OTD** (`6.56d` median duration, `R$ 15.45` avg freight), whereas Interstate orders (`n = 61,642`) drop to **90.72% OTD** (`12.80d` median duration, `R$ 26.90` avg freight).
* **Rio de Janeiro (`RJ`) Network Bottleneck**: RJ (`n = 12,330` eligible) suffers **86.50% OTD** (`1,664` delayed, `13.50%` delay rate), generating **21.3%** of all platform delays. Crucially, when holding seller origin constant (**São Paulo sellers only**) inside the equivalent **300–600 km distance band**, SP→RJ orders are delayed **15.0%** (`n = 6,572`) vs. **6.5%** for SP→MG (`n = 5,018`), proving the bottleneck sits in RJ carrier/last-mile networks rather than merchant packaging or freight pricing.
* **Northeast Long-Haul Exposure**: States with $N \ge 100$ showing the highest late rates cluster in the North/Northeast: **AL (`23.93%`, `n=397`)**, **MA (`19.75%`, `n=714`)**, **PI (`16.07%`, `n=473`)**, **CE (`15.34%`, `n=1,278`)**, **SE (`15.27%`, `n=334`)**, and **BA (`14.02%`, `n=3,252`, `19.34d` mean duration)**.
* **Regional Hub Upper Bound Simulation**: Because late orders in RJ average `12.85 days` late, cutting transit by 2–3 days via regional hubs alone rescues **18.3%–24.0%** (`349–458` orders) in RJ/ES and **19.3%–25.2%** (`250–326` orders) in the Northeast—meaning hub investments must be paired with **carrier SLA renegotiation and promise-date recalibration**.

### 4.4 Customer Experience Non-Linear Decay
Customer sentiment degrades sharply in step-function brackets as delivery slips past promised dates (`reports/figures/rating_decay_curve.png`):

| Delay Severity Bracket | Eligible Orders | Reviewed Orders | Avg Review Score | 1-Star Rate (%) | 5-Star Rate (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **On-Time / Not Delayed** | 88,459 | 87,979 | **4.29 ★** | **6.55%** | **62.44%** |
| **1 – 3 Days Late** | 2,660 | 2,634 | **3.77 ★** | **13.71%** | 43.20% |
| **4 – 7 Days Late** | 1,817 | 1,771 | **2.32 ★** | **53.02%** | 18.07% |
| **8 – 14 Days Late** | 1,790 | 1,748 | **1.75 ★** | **68.02%** | 7.89% |
| **> 14 Days Late** | 1,555 | 1,504 | **1.71 ★** | **69.41%** | 6.98% |

Notice the sharpest cliff occurs between **1–3 days late (`3.77 ★`)** and **4–7 days late (`2.32 ★`)**, where 1-star dissatisfaction nearly quadruples from `13.71%` to `53.02%`.

---

## 5. Prioritized Bottlenecks & Strategic Action Plan

Using the composite scoring formula $\text{Priority Score} = \frac{\text{Delayed Orders} \times \text{Avg Delay Days} \times (1 + \text{Rating Penalty})}{100}$ (`reports/prioritized_issue_list.csv`), below are the five ranked interventions:

| Rank | Issue ID | Operational Bottleneck | Volume Affected | Delayed Orders | Delay Rate | Avg Delay (Late) | Revenue at Risk (BRL) | Priority Score |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | `ISSUE-03` | Chronic Merchant Dispatch Lags ($>4\text{d}$) | 24,990 | **3,516** | 14.07% | 9.41 d | R$ 580,679.12 | **405.59** |
| **2** | `ISSUE-01` | Rio de Janeiro (RJ) Corridor Congestion | 12,330 | **1,664** | 13.50% | 12.85 d | R$ 238,881.29 | **254.63** |
| **3** | `ISSUE-02` | Weekend Packaging Freeze (Fri–Sat) | 24,193 | **1,956** | 8.08% | 10.06 d | R$ 289,455.72 | **203.72** |
| **4** | `ISSUE-05` | Northeast Long-Haul Corridor (Bahia / BA) | 3,252 | **456** | 14.02% | 11.11 d | R$ 71,784.02 | **62.10** |
| **5** | `ISSUE-04` | Bulky Freight Promise Underestimation | 2,063 | **189** | 9.16% | 11.43 d | R$ 38,019.25 | **28.28** |

### Recommended Concrete Policies & Simulated Uplift
1. **REC-01 — Targeted 48-Hour Seller Dispatch SLA**: Focus audits, automated pre-cutoff alerts, and ranking weight penalties on chronic laggers (`>4d` dispatch) and the 3 low-compliance high-volume hubs identified in Week 3 rather than uniform seller penalties. *Projected Effect*: +1.29 pp OTD uplift (~1,240 late deliveries prevented).
2. **REC-02 — Rio de Janeiro Secondary Carrier & Promise Recalibration**: Open formal corridor SLA reviews on **SP→RJ**, contract a secondary last-mile carrier / regional cross-dock hub in metro RJ, and recalibrate RJ checkout promises until transit times stabilize. *Projected Effect*: Reduces RJ delay rate from `13.50%` toward `<7.5%` (~1,030 late deliveries avoided).
3. **REC-03 — Friday 2:00 PM Cutoff & Saturday Carrier Sweeps**: Align seller dispatch deadlines (`shipping_limit_date`) cleanly with approval timestamps and incentivize Saturday morning carrier sweeps for weekend checkout volume. *Projected Effect*: Cuts weekend dispatch latency by `>1.0 day` (~890 late deliveries avoided).
4. **REC-04 — Dynamic Checkout Promise Buffering (Bulky Freight & NE Long-Haul)**: Apply category-specific `+3 to +5 business day` buffers to bulky furniture/appliance SKUs (`is_bulky_freight = 1`) and realistic Northeast line-haul transit windows. *Projected Effect*: ~360 delayed bulky orders shifted on-time.
* **Combined Modeled Program Uplift**: **+3.52 pp total OTD gain (`91.88%` → `95.40%`)**, avoiding ~**3,380 delayed deliveries** per equivalent multi-year volume cycle (`reports/figures/fig8_operational_roi_simulation.png`).

---

## 6. Interactive Dashboard & Post-Implementation Monitoring Governance

### 6.1 Dashboard Executive Validation
[`dashboard/logistics_kpi_dashboard.html`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/dashboard/logistics_kpi_dashboard.html) provides an offline, accessible executive dashboard export featuring dynamic cross-filtering across Date Range, Macro-Region, Destination State, Route Type (`Intrastate`/`Interstate`), and Warehouse Processing Tier, backed by Power BI Star Schema tables and Power Query scripts in [`dashboard/README_POWERBI_SETUP.md`](file:///Users/meow/.gemini/antigravity/scratch/ecommerce_logistics_analysis/dashboard/README_POWERBI_SETUP.md).

![Executive Overview Dashboard Snapshot](figures/pbi_page1_executive_overview.png)

### 6.2 Post-Implementation Measures to Track
Once policies REC-01 through REC-04 roll out, operations teams should monitor the following metrics weekly in Power BI:

| Tracking Metric | Current Baseline | Post-Rollout Target | Alert Threshold | Cadence & Owner |
| :--- | :---: | :---: | :---: | :--- |
| **Platform OTD Rate (%)** | 91.88% | **≥ 95.00%** | Drop `< 92.5%` in any month | Weekly / Ops Lead |
| **Seller $\le 48\text{h}$ SLA Compliance Rate** | 44.65% | **≥ 70.00%** | Chronic hubs `< 80%` SLA | Weekly / Seller Ops |
| **RJ Interstate Delay Rate (%)** | 13.50% | **< 7.50%** | Weekly SP→RJ `> 9.5%` | Bi-Weekly / Carrier Mgmt |
| **Weekend Avg Processing Time** | 4.06 days (Fri–Sat avg) | **≤ 2.50 days** | Weekend lag `> 3.0d` | Weekly / Fulfillment Ops |
| **1-Star Review Rate on Late Orders** | 46.14% | **< 30.00%** | Surge multiplier `> 5.0×` | Monthly / CX Analytics |

---

## 7. Methodological Caveats & Dataset Limitations

To prevent over-extrapolation when presenting findings to stakeholders, five empirical boundaries apply:
1. **Absence of Explicit Carrier Identifiers**: The public Olist schema does not include `carrier_id` or `carrier_name`. Transit variance reflects aggregate road/corridor performance per origin seller and destination state rather than attributable named carriers—making carrier-ID logging a prerequisite instrumentation upgrade.
2. **Associative Findings vs. Causal Proof**: Late delivery correlates strongly with lower customer ratings (`4.29 ★` vs. `2.57 ★`), yet product defects, damaged packaging, or poor customer support may act as unmeasured confounders. Likewise, `75.56%` of breached seller deadlines still delivered on time due to checkout slack.
3. **ZIP-Prefix Centroid Distances**: Route distances (`300–600 km` bands) rely on straight-line great-circle centroids rather than true highway mileage, and `0.5%` of orders lack complete geolocation matches.
4. **Static Simulation Assumptions**: Counterfactual OTD improvements assume carrier transit stability when seller handling accelerates and omit hub capital costs or inventory duplication overhead.
5. **Cancellation Timing**: Because `93.9%` (`1,159 / 1,234`) of canceled/unavailable orders drop out before carrier handoff without reason codes, seller stockout vs. buyer remorse cancellation drivers cannot be separated in current logs.
