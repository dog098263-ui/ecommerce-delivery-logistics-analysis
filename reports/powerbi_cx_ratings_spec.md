# Power BI Page 4 Specification: Customer Experience & Rating Decay
**Project 1: E-commerce Delivery & Logistics Performance Analysis**  
**Owner**: Bhagyashree (`Bhagyashree-2004`) | **Branch**: `feature/bhagyashree-cx-ratings-dashboard`

---

## 1. Visual Scope & Sentiment Elasticity
Quantifies the relationship between late deliveries, heavy freight complexity (`>10 kg` / furniture), and customer review degradation across `94,636` reviewed eligible deliveries.

## 2. Dashboard Page 4 Visual Layout (`pbi_page4_rating_decay.png`)
1. **KPI Impact Strip**:
   * `Avg_Review_Score_On_Time`: **4.29 / 5.0** (`6.55%` 1-star, `62.44%` 5-star; `n=87,979`)
   * `Avg_Review_Score_Delayed`: **2.57 / 5.0** (`46.14%` 1-star; `n=6,657`)
   * `Satisfaction Gap`: **−1.73 stars** | `Delayed_1_Star_Surge_Ratio`: **7.04×**
2. **Chart A — Customer Rating Decay Curve & 1-Star Incidence**:
   * **On-Time** (`n=88,459`): `4.29 / 5` (`6.55%` 1-star)
   * **1–3 Days Late** (`n=2,660`): `3.77 / 5` (`13.71%` 1-star)
   * **4–7 Days Late** (`n=1,817`): `2.32 / 5` (`53.02%` 1-star — critical cliff!)
   * **8–14 Days Late** (`n=1,790`): `1.75 / 5` (`68.02%` 1-star)
   * **>14 Days Late** (`n=1,555`): `1.71 / 5` (`69.41%` 1-star)
3. **Chart B — Package Weight Band & Dynamic Buffering Simulation**:
   * Parcels `>10 kg` (`n=5,262`) suffer `10.13%` delay (`14.89d` avg, `3.90` rating) vs. `<=1 kg` (`7.81%`, `12.09d`, `4.19`).
   * Adding a **+4 business day buffer** across Heavy/Bulky orders (`n=14,011`) increases category OTD from **91.21%** to **94.58%**.

## 3. Page Slicers & Guardrails
* Slicers: `Dim_Product_Category[primary_category]`, `Dim_Product_Category[is_bulky_freight]`, `Fact_Orders[delay_severity_bucket]`.
* Analytical Guardrail: Lower ratings show strong statistical association rather than isolated causal proof (defects/damages may co-occur).

![Page 4 Visual Preview](figures/pbi_page4_rating_decay.png)
