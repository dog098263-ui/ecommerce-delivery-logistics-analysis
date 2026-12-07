# Data Analytics Internship Capstone Report
**Project 1: E-Commerce Delivery & Logistics Performance Analysis**  
**Intern & Lead Analyst**: Aman Shakil (`dog098263-ui`)  
**Collaborators**: Abhijith V (`Me-Abhijith-V`), Akhila Nair (`akhila-nair2005`), Bhagyashree (`Bhagyashree-2004`), Adbot (`adbot-47`)  
**Repository**: [https://github.com/dog098263-ui/ecommerce-delivery-logistics-analysis](https://github.com/dog098263-ui/ecommerce-delivery-logistics-analysis)

> **Editable Submission Formats Available**: [`Internship_Report.docx`](Internship_Report.docx) | [`Internship_Report.pdf`](Internship_Report.pdf) | [`Internship_Presentation.pptx`](Internship_Presentation.pptx) | [`Final_Presentation_Deck.pdf`](Final_Presentation_Deck.pdf)

---

## Executive Abstract
Analyzing **99,441 placed orders** across nine relational tables from the Olist Brazilian E-Commerce dataset (2016–2018), this four-week capstone delivers an audited SQLite/Python analytical pipeline, a 5-table Power BI Star Schema, a 4-page accessible interactive dashboard, and a quantified operational improvement plan. Baseline **On-Time Delivery (OTD) stands at 91.88%** (`88,459 / 96,281` eligible deliveries) with a **1.24% cancellation rate** (`1,234` orders). End-to-end duration averages **12.57 days**, split into **3.23 days warehouse dispatch (25.7%)** and **9.33 days carrier transit (74.3%)**. Delayed orders average **9.55 days late**, coinciding with a **−1.73 star drop** in reviews (`4.29` on-time vs. `2.57` delayed) and a **7.04× surge in 1-star ratings**. Four prioritized operational interventions project a **+3.52 pp OTD uplift (91.88% → 95.40%)**, preventing ~**3,380 late deliveries**.

---

## Chapters Summary & Links
1. **Introduction & Objectives**: Operational visibility, strict KPI governance, multi-segment benchmarking, customer experience correlation, and actionable decision support.
2. **Technology Stack**: SQLite 3, Python 3.14 (Pandas, NumPy, Matplotlib/Seaborn), Power BI Star Schema + 17 DAX measures ([`powerbi_dax_measures.md`](powerbi_dax_measures.md)), 4-Page HTML Dashboard ([`../dashboard/logistics_kpi_dashboard.html`](../dashboard/logistics_kpi_dashboard.html)), and Git feature-branch workflows.
3. **Dataset Governance & 3-Way Reconciliation**: Zero raw deletions; `9,803` multi-item and `551` multi-review orders pre-aggregated to unique `order_id` grain (`0` duplicates); `197` anomalous/incomplete records isolated via `is_eligible_otd = 1`; **12/12 SQLite checks matched with 0.00 drift** via [`../src/powerbi_data_model.py`](../src/powerbi_data_model.py).
4. **4-Week Lifecycle & Team Contributions**: Weekly breakdown across all 5 members covering Weeks 1–4 notebooks, deep dives, PR reviews (`#7`, `#8`, `#14`), and capstone assets.
5. **Empirical Findings**:
   * **Historical Shocks**: Nov 2017 Black Friday (`85.69%` OTD, 3-week backlog) & Mar 2018 carrier crunch (`78.64%` OTD).
   * **Seller Dispatch SLA**: Chronic laggers (`>4d`, `24,990` orders) hit `85.93%` OTD vs `94.88%` Fast (`<=2d`); deadline breaches suffer `24.44%` late rate vs `6.50%` compliant (**3.76×**).
   * **Regional Corridors**: RJ (`13.50%` late, `1,664` orders = `21.3%` of all delays); controlled `300–600 km` SP-origin check confirms `SP->RJ` (`15.0%` late) doubles `SP->MG` (`6.5%`).
   * **Rating Decay & Bulky Freight**: Sharp rating cliff at 4–7d late (`2.32` stars, `53.02%` 1-star); `+4d` dynamic promise buffering raises Heavy/Bulky OTD from `91.21%` to `94.58%`.
6. **Prioritized Matrix & Simulated ROI**: Full scorecard (`ISSUE-03` Score `405.59`, `ISSUE-01` `254.63`, `ISSUE-02` `203.72`, `ISSUE-05` `62.10`, `ISSUE-04` `28.28`) plus REC-01 to REC-04 targeting `95.40%` OTD and weekly post-rollout alerts.
7. **Limitations & Key Learnings**: Discloses absence of explicit `carrier_id`, correlation vs. causation boundaries, ZIP-centroid distances, static counterfactual assumptions, and pre-dispatch cancellation gaps.
