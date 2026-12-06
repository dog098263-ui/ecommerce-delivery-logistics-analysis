# Executive Presentation Deck: E-Commerce Delivery & Logistics Performance Analysis
**Project 1: Four-Week Capstone Presentation (10 Slides)**  
**Presenters**: Aman Shakil (Lead), Abhijith V, Akhila Nair, Bhagyashree, Adbot  
**Dataset**: Olist Brazilian E-Commerce Dataset (99,441 Orders, Sep 2016 – Oct 2018)

---

### Slide 1: Business Context & Problem Statement
* **Objective**: Protect marketplace customer satisfaction and delivery reliability across 99,441 Brazilian e-commerce orders without fabricating external telemetry.
* **Why It Matters**: Late deliveries directly drive 1-star ratings (**7.04× surge**), inflate support inquiries, and concentrate operational churn risk in long-haul and metropolitan congestion corridors.
* *Speaker Notes*: Introduce the business problem from the project brief—distinguishing observed correlations from proven causes and adhering strictly to available order/item/review/geolocation fields.

---

### Slide 2: Data Architecture, Quality Audit & Exclusions
* **Relational Star Schema (`src/powerbi_data_model.py`)**: `Fact_Orders` (99,441 rows at unique `order_id` grain) linked to `Dim_Date` (774d), `Dim_Customer_Location` (4,310), `Dim_Seller_Location` (3,089 hubs), and `Dim_Product_Category` (74).
* **Data Integrity & Audit Exclusions**: Zero raw rows deleted. Exactly **197 non-eligible rows** isolated via `is_eligible_otd = 1` (`165` carrier dispatch < purchase, `23` delivery < dispatch, `8` delivered null timestamps, plus status edge anomalies).
* **Grain Normalization**: Multi-item (`9,803`) and multi-review (`551`) orders aggregated cleanly prior to joining. Reconciled with **0.00 drift** across SQLite (`logistics.db`), Pandas, and OLAP Dashboard (`12/12` checks).

---

### Slide 3: Baseline Logistics KPI Scorecard
* **Eligible Delivered Orders**: **96,281** (out of **99,441** placed checkouts)
* **On-Time Delivery (OTD) Rate**: **91.88%** (`88,459` on-time vs. `7,822` delayed)
* **Cancellation / Unavailability Rate**: **1.24%** (`1,234` orders; `93.9%` occur before carrier pickup)
* **Mean Total Delivery Duration**: **12.57 days** (Median: `10.23d`, P95: `29.29d`)
  * **Warehouse Processing**: `3.23 days` (**25.7%** of total wait time)
  * **Carrier Transit**: `9.33 days` (**74.3%** of total wait time)
* **Mean Delay When Late**: **9.55 days** (Median: `5.81 days`)

---

### Slide 4: Historical Reliability Shocks & Weekend Dispatch Lag
* **Two Structural System Shocks** (`fig9_monthly_otd_and_latency_trend.png`):
  * **Black Friday 2017 (`2017-11`)**: Volume surged +62.8% MoM (`7,288` eligible orders), depressing OTD to **85.69%**. Peak week (`2017-11-20`, `2,915` orders) dropped to **80.62% OTD** with a **3-week backlog recovery** curve.
  * **Early-2018 Network Disruption (`2018-02` to `2018-03`)**: Carrier transit climbed to `13.38d` and total delivery hit `16.95d`, pushing OTD down to **84.01%** (Feb) and **78.64%** (Mar).
* **Friday 2:00 PM Packaging Freeze**: Friday checkouts `>=14:00` (`n=7,633`) average **4.47 days** warehouse processing (`8.83%` delayed) vs. Tuesday morning baselines of **2.78 days**.

---

### Slide 5: Merchant Dispatch SLAs & Compliance Hubs (Page 2 Insights)
* **Dispatch Tier Stratification**:
  * **Fast ($\le 2\text{d}$, `44.65%`)**: **94.88% OTD** (`9.97d` total delivery, `4.27` rating)
  * **Chronic Lag ($>4\text{d}$, `25.96%`, `24,990` orders)**: **85.93% OTD** (**−8.95 pp**, `17.13d` total, `3.93` rating)
* **Deadline Breaches (`shipping_limit_date`)**: Breached orders (`n=8,707`) suffer **24.44% delay** vs **6.50%** compliant (**3.76× risk**).
* **Top 50 Hubs Proof Point**: Volume #1 hub (`6560211a...`, `1,838` orders) achieves **99.40%** SLA compliance, while **3 Low-Compliance hubs (`68.5%–73.5%`)** account for concentrated breaches. A 48h cap counterfactual on bottom 10 hubs raises SLA from **79.12%** to **99.98%**.

---

### Slide 6: Geographic Disparities & Corridor Bottlenecks (Page 3 Insights)
* **Intrastate vs. Interstate Split**: Intrastate (`n=34,639`) = **93.93% OTD** (`6.56d` median); Interstate (`n=61,642`) = **90.72% OTD** (`12.80d` median).
* **Rio de Janeiro (`RJ`) Flagship Bottleneck**: `12,330` eligible orders, `1,664` delayed (**13.50%** delayed = **21.3%** of all platform delays).
* **Controlled SP-Origin Benchmark (`300–600 km`)**: Holding seller state constant (`SP`), `SP -> RJ` (`n=8,143`) is **15.52% delayed** overall (`15.0%` in `300–600 km`) vs `6.36%` for `SP -> MG`, isolating carrier/last-mile network friction in RJ.
* **Northeast Long-Haul Exposure**: Northeast region (`n=9,031`) hits **85.66% OTD** (`AL` 23.93% late, `MA` 19.75%, `BA` 14.02%).

---

### Slide 7: Customer Experience Cost — The Rating Decay Cliff (Page 4 Insights)
* **Delayed Satisfaction Collapse**: On-Time **4.29 / 5** (`6.55%` 1-star) vs. Delayed **2.57 / 5** (`46.14%` 1-star) $\to$ **−1.73★ gap** & **7.04× 1-star surge**.
* **Step-Function Decay Cliff**:
  * On-Time: `4.29` | 1–3d Late: `3.77` (`13.7%` 1★) | **4–7d Late: `2.32` (`53.0%` 1★)** | >14d Late: `1.71` (`69.4%` 1★).
* **Heavy/Bulky Category Penalty**: `>10 kg` parcels (`n=5,262`) suffer `10.13%` delay (`3.90` rating); `office_furniture` averages `20.70 days` delivery and `3.65` stars.

---

### Slide 8: Prioritized Issue Matrix & Targeted Policies
1. **`ISSUE-03` (Score `405.59`)**: Chronic Merchant Dispatch Lags ($>4\text{d}$, `24,990` vol, `3,516` late) $\to$ **REC-01: Targeted 48h Seller SLA**.
2. **`ISSUE-01` (Score `254.63`)**: Rio de Janeiro Congestion (`12,330` vol, `1,664` late) $\to$ **REC-02: RJ Carrier Diversification & Promise Recalibration**.
3. **`ISSUE-02` (Score `203.72`)**: Weekend Packaging Freeze (`24,193` vol, `1,956` late) $\to$ **REC-03: Friday 2 PM Cutoff & Saturday Carrier Sweeps**.
4. **`ISSUE-05` (`62.10`) & `ISSUE-04` (`28.28`)**: Bahia Long-Haul & Bulky Freight (`14,011` cohort) $\to$ **REC-04: Dynamic `+3 to +5d` Checkout Buffering** (lifts Heavy/Bulky OTD `91.21% -> 94.58%` with `+4d`).

---

### Slide 9: Interactive 4-Page Dashboard & Simulated ROI Impact
* **4-Page BI Suite (`dashboard/logistics_kpi_dashboard.html`)**: Reconciled Star Schema model powering interactive filtering across Executive Overview, Dispatch SLA, Regional Corridors, and CX Rating Decay.
* **Simulated Combined Impact (`fig8_operational_roi_simulation.png`)**: Full rollout across REC-01 to REC-04 projects **+3.52 pp OTD uplift (`91.88%` $\to$ `95.40%`)**, eliminating ~**3,380 delayed deliveries** annually.

---

### Slide 10: Governance, Caveats & Post-Rollout Monitoring
* **Limitations Disclosed**: No explicit `carrier_id` column in Olist schema (carrier telemetry logging is top data engineering recommendation); rating drops show statistical correlation rather than proven sole causation; distances use ZIP centroids; `93.9%` of cancellations lack reason codes pre-handoff.
* **Post-Implementation KPIs Tracked Weekly**: Overall OTD ($\ge 95.0\%$), Seller $\le 48\text{h}$ SLA ($\ge 70\%$), SP→RJ Delay ($< 7.5\%$), Fri–Sat Processing ($\le 2.5\text{d}$), Delayed 1-Star Rate ($< 30\%$).
