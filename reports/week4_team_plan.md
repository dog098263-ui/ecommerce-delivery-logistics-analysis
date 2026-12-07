# Week 4: Team Work Division & Collaboration Roadmap
**Project 1: E-commerce Delivery & Logistics Performance Analysis**  
**Engineering Focus**: Power BI Dashboard, Operational Improvement Report & Executive Presentation

---

## 👥 Team Roles & Responsibilities

| Member | GitHub Username | Role & Assigned Investigation | Feature Branch | Primary Deliverables |
| :--- | :--- | :--- | :--- | :--- |
| **Aman Shakil (Lead)** | `dog098263-ui` | Dashboard Architecture, Executive Overview (Page 1) & Final Operational Improvement Report | `feature/aman-dashboard-executive-and-final-report` | `reports/final_operational_improvement_report.md`<br>`reports/powerbi_dax_measures.md`<br>`src/powerbi_data_model.py`<br>`dashboard/` exports |
| **Abhijith V** | `Me-Abhijith-V` | Carrier & Warehouse SLA Diagnostics (Page 2) | `feature/abhijith-carrier-sla-dashboard` | `notebooks/04_carrier_sla_dashboard_prep.ipynb`<br>`reports/powerbi_carrier_sla_spec.md`<br>`reports/figures/pbi_page2_carrier_sla.png` |
| **Akhila Nair** | `akhila-nair2005` | Regional Logistics & Geographic Corridor View (Page 3) | `feature/akhila-regional-logistics-dashboard` | `notebooks/04_regional_dashboard_prep.ipynb`<br>`reports/powerbi_regional_spec.md`<br>`reports/figures/pbi_page3_regional_corridors.png` |
| **Bhagyashree** | `Bhagyashree-2004` | Customer Experience & Rating Decay Visualizer (Page 4) | `feature/bhagyashree-cx-ratings-dashboard` | `notebooks/04_cx_ratings_dashboard_prep.ipynb`<br>`reports/powerbi_cx_ratings_spec.md`<br>`reports/figures/pbi_page4_rating_decay.png` |
| **Adbot** | `adbot-47` | Temporal Backlog & Peak Seasonality Diagnostics + Final Presentation Deck | `feature/adbot-seasonality-and-presentation` | `notebooks/04_seasonality_and_backlog_prep.ipynb`<br>`reports/final_presentation_deck.md`<br>`reports/figures/pbi_temporal_backlog.png` |

---

## 📅 Daily Commit Targets (Monday – Friday)

```text
Day 1 (Mon, Nov 30): Branch Setup, Star Schema Data Model & Visual Wireframes
Day 2 (Tue, Dec 01): DAX Measures Implementation, Core Visuals & Interactive Slicers
Day 3 (Wed, Dec 02): Cross-Validation with Source Dataset, Drill-Throughs & Tooltips
Day 4 (Thu, Dec 03): Comprehensive Operational Improvement Report & Presentation Deck Synthesis
Day 5 (Fri, Dec 04): Final Dashboard Validation, QA Verification, README & Pull Requests to Main
```

---

## 📋 Detailed Task Breakdown by Team Member

### 1. Aman Shakil (`dog098263-ui`) — Lead: Dashboard Architecture, Page 1 & Final Report
* **Primary Scope**: Design the master Power BI data model star schema, build Dashboard Page 1 (Executive Overview), compile the comprehensive final report, and manage repo releases.
* **Daily Plan**:
  * **Day 1**: Formalize the star schema data model linking `Fact_Orders` (using `data/processed/validated_kpi_dataset.csv`) to `Dim_Date`, `Dim_Customer_Location`, `Dim_Seller_Location`, and `Dim_Product_Category`. Author `reports/powerbi_dax_measures.md` with standardized DAX formulas.
  * **Day 2**: Build Page 1 (Executive Overview) in Power BI containing top-line KPI Cards (Total Eligible Delivered: 96,281 of 99,441 placed; On-Time Delivery Rate: 91.88%; Cancellation Rate: 1.24%; Mean Delivery Duration: 12.57 days; Mean Delay When Late: 9.55 days), historical monthly trendlines, and high-level slicers (Date range, State, Status).
  * **Day 3**: Reconcile all dashboard aggregate totals against SQLite `data/interim/logistics.db` and pandas KPI engines to guarantee 100% calculation accuracy.
  * **Day 4**: Draft `reports/final_operational_improvement_report.md` combining data quality governance, root causes from Weeks 2–3, four high-ROI operational policies, simulated ROI (+3.52% OTD uplift), and long-term monitoring KPIs.
  * **Day 5**: Review all 4 team members' Pull Requests, verify visual alignment and DAX integrity, merge into `main`, and finalize the repository `README.md`.

### 2. Abhijith V (`Me-Abhijith-V`) — Carrier & Warehouse SLA Diagnostics (Page 2)
* **Primary Scope**: Build the carrier and merchant fulfillment diagnostics view, highlighting shipping SLA compliance and handoff efficiency.
* **Daily Plan**:
  * **Day 1**: Create `notebooks/04_carrier_sla_dashboard_prep.ipynb` and export aggregated carrier & merchant SLA performance metrics.
  * **Day 2**: Implement Page 2 visual components:
    * Carrier Performance Matrix: Volume vs. OTD Rate vs. Mean Transit Days.
    * Merchant Dispatch SLA distribution: % orders shipped within $\le 48\text{ hours}$ vs. $>96\text{ hours}$.
    * Seller Tiering Table: Consistently Fast vs. Chronic Laggers with average rating impact.
  * **Day 3**: Add interactive slicers for Carrier selection, Merchant State, and Shipping SLA compliance flag (`is_delayed_dispatch`).
  * **Day 4**: Document visual design logic, DAX calculations, and insights in `reports/powerbi_carrier_sla_spec.md`.
  * **Day 5**: Save high-resolution visual capture `reports/figures/pbi_page2_carrier_sla.png` and submit Pull Request.

### 3. Akhila Nair (`akhila-nair2005`) — Regional Logistics & Geographic Corridor View (Page 3)
* **Primary Scope**: Build the geographic logistics view focusing on state-level delay disparities and key transport corridors.
* **Daily Plan**:
  * **Day 1**: Create `notebooks/04_regional_dashboard_prep.ipynb` and prepare geographical dimension tables with regional lat/long coordinates.
  * **Day 2**: Implement Page 3 visual components:
    * Brazil State Map / Heatmap colored by On-Time Delivery Rate (highlighting RJ at 13.50% delay rate and North/Northeast states >15–20%).
    * Top 10 Inter-State Corridors Bar Chart (Origin SP to Destination RJ, MG, PR, BA, RS) showing volume vs. delay rate.
    * Freight Cost vs. Transit Duration scatter plot by distance band (<250 km, 250–500 km, 500–1000 km, 1000+ km).
  * **Day 3**: Configure interactive cross-filtering: clicking a destination state filters the origin seller states and average transit duration.
  * **Day 4**: Document visual hierarchy and geographic findings in `reports/powerbi_regional_spec.md`.
  * **Day 5**: Save high-resolution visual capture `reports/figures/pbi_page3_regional_corridors.png` and submit Pull Request.

### 4. Bhagyashree (`Bhagyashree-2004`) — Customer Experience & Rating Decay Visualizer (Page 4)
* **Primary Scope**: Build the customer experience impact page demonstrating how fulfillment failures translate into review penalties.
* **Daily Plan**:
  * **Day 1**: Create `notebooks/04_cx_ratings_dashboard_prep.ipynb` to aggregate review score breakdowns by delivery delay brackets.
  * **Day 2**: Implement Page 4 visual components:
    * Review Score Breakdown (1★ to 5★ stacked bar) comparing On-Time (avg 4.29★) vs. Delayed (avg 2.57★).
    * Rating Decay Curve: Line chart showing step-down drops in average rating as delays increase (On-Time $\to$ 1–3 days late $\to$ 4–7 days late $\to$ 8–14 days late $\to$ >14 days late at 1.42★).
    * 1-Star Review Surge Metric Card: Highlight the **7.04× surge** in 1-star reviews for delayed shipments.
    * Bulky Freight Dissatisfaction Index: Furniture & appliances delay penalty breakdown.
  * **Day 3**: Configure dynamic drill-through from overall customer ratings into product category sentiment.
  * **Day 4**: Document findings and visual specs in `reports/powerbi_cx_ratings_spec.md`.
  * **Day 5**: Save high-resolution visual capture `reports/figures/pbi_page4_rating_decay.png` and submit Pull Request.

### 5. Adbot (`adbot-47`) — Temporal Backlog, Peak Seasonality & Final Presentation Deck
* **Primary Scope**: Build temporal backlog diagnostics and synthesize the final executive presentation slide deck.
* **Daily Plan**:
  * **Day 1**: Create `notebooks/04_seasonality_and_backlog_prep.ipynb` evaluating weekday ordering vs. weekend dispatch delays.
  * **Day 2**: Build visual components for temporal patterns:
    * Weekday Order vs. Fulfillment Lag chart: Friday/Saturday orders taking 3.8–4.1 days to dispatch vs. 2.7 days for Monday orders.
    * Black Friday 2017 Volume Surge & Backlog Recovery curve (showing 3-week backlog clearing cycle).
  * **Day 3**: Save visual component `reports/figures/pbi_temporal_backlog.png`.
  * **Day 4**: Author the comprehensive executive slide deck in `reports/final_presentation_deck.md` (and export PDF slides):
    * Slide 1: Title, Executive Context & Problem Statement
    * Slide 2: Data Pipeline, Source Provenance & Data Quality Audit
    * Slide 3: Executive KPI Baseline (91.88% OTD, 12.57d Lead Time, 1.24% Cancellation)
    * Slide 4: Root Cause Breakdown (Warehouse Dispatch vs. Carrier Transit vs. Regional Corridors)
    * Slide 5: The Cost of Delays: Customer Review Decay & 1-Star Surge
    * Slide 6: Interactive Power BI Dashboard Architecture & 4-Page Overview
    * Slide 7: Operational Policy Interventions (4 High-ROI Initiatives)
    * Slide 8: Simulated ROI & Impact Projection (+3.52% OTD Uplift, 3,380 Saved Orders)
    * Slide 9: Post-Implementation Monitoring Plan & Governance
  * **Day 5**: Final review of slide timing and speaker notes, submit Pull Request.

---

## 📐 Power BI Architecture & Standardized DAX Definitions

To ensure total analytical consistency across all pages, all team members will use these standardized DAX measure definitions:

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

// 5. Cancellation Rate (%)
Cancellation_Rate = 
DIVIDE(
    CALCULATE(COUNTROWS(Fact_Orders), Fact_Orders[order_status] IN {"canceled", "unavailable"}),
    COUNTROWS(Fact_Orders),
    0
) * 100

// 6. Average Total Delivery Duration (Days)
Avg_Delivery_Duration_Days = 
AVERAGEX(
    FILTER(Fact_Orders, Fact_Orders[order_status] = "delivered" && NOT(ISBLANK(Fact_Orders[total_delivery_duration_days]))),
    Fact_Orders[total_delivery_duration_days]
)

// 7. Average Delay Days (Delayed Orders Only)
Avg_Delay_Days_Delayed_Only = 
CALCULATE(
    AVERAGE(Fact_Orders[delay_days]),
    Fact_Orders[is_delayed] = 1
)

// 8. Seller Dispatch SLA Compliance Rate (<= 48 Hours)
Seller_SLA_Compliance_Rate = 
DIVIDE(
    CALCULATE([Total_Delivered_Orders], Fact_Orders[seller_handling_days] <= 2.0),
    [Total_Delivered_Orders],
    0
) * 100

// 9. Average Review Score
Avg_Review_Score = 
AVERAGE(Fact_Orders[review_score])

// 10. Percentage 1-Star Reviews (%)
Pct_1_Star_Reviews = 
DIVIDE(
    CALCULATE(COUNTROWS(Fact_Orders), Fact_Orders[review_score] = 1),
    COUNTROWS(FILTER(Fact_Orders, NOT(ISBLANK(Fact_Orders[review_score])))),
    0
) * 100
```

---

## 🛠 Daily Git Protocol for Team Members

```bash
# Step 1: Ensure local main is synchronized with origin
git checkout main
git pull origin main

# Step 2: Create and switch to your assigned Week 4 feature branch
git checkout -b feature/<your-assigned-week4-branch>

# Step 3: Work on assigned daily targets, stage, and commit with conventional messages
git add .
git commit -m "feat(week4): [concise description of deliverable]"

# Step 4: Push feature branch to GitHub
git push -u origin feature/<your-assigned-week4-branch>

# Step 5: Open a Pull Request against main on GitHub for lead review
```
