# Power BI Page 2 Specification: Carrier & Warehouse SLA Diagnostics
**Project 1: E-commerce Delivery & Logistics Performance Analysis**  
**Owner**: Abhijith V (`Me-Abhijith-V`) | **Branch**: `feature/abhijith-carrier-sla-dashboard`

---

## 1. Visual Scope & Schema Constraint
* **Olist Schema Disclosure**: Public Olist tables do not contain an explicit `carrier_id` or `carrier_name` field. Fulfillment execution is therefore tracked by decomposing **seller dispatch speed (`Dim_Seller_Location`, `order_processing_time_days`)**, **`shipping_limit_date` deadline compliance**, and **mid-mile/last-mile transit (`carrier_transit_time_days`)**.

## 2. Dashboard Page 2 Visual Layout (`pbi_page2_carrier_sla.png`)
1. **Top KPI Strip**:
   * `Seller_48h_SLA_Compliance_Rate` (`44.65%` Fast $\le 2\text{d}$ across `96,281` eligible orders)
   * `Avg_Order_Processing_Days` (`3.23 days`, 25.7% of total lifecycle)
   * `Avg_Carrier_Transit_Days` (`9.33 days`, 74.3% of total lifecycle)
   * Chronic Lag Share (`25.96%` / `24,990` orders taking $>4\text{d}$ to dispatch)
2. **Chart A — OTD Rate by Seller Dispatch Speed Tier**:
   * Fast ($\le 2\text{d}$, `n=42,990`): **94.88% OTD** (`9.97d` total delivery, `4.27` review)
   * Moderate ($2\text{--}4\text{d}$, `n=28,301`): **92.56% OTD** (`12.48d` total delivery, `4.18` review)
   * Chronic Lag ($>4\text{d}$, `n=24,990`): **85.93% OTD** (`17.13d` total delivery, `3.93` review)
3. **Chart B — Customer Delay Rate by Seller Shipping Deadline Compliance**:
   * Compliant ($\le$ `shipping_limit_date`, `n=87,574`): **6.50% Delayed** (`93.50%` OTD, `4.20` avg review)
   * Breached ($>$ `shipping_limit_date`, `n=8,707`): **24.44% Delayed** (`75.56%` OTD — **3.76×** delay incidence)
4. **Top 50 Hub Benchmark Table**:
   * Highlights highest-volume compliant hub (`6560211a...`, `1,838` orders, `99.40%` SLA) vs. 3 chronic low-compliance high-volume hubs (`<75%` SLA).

## 3. Page Slicers & Cross-Filtering
* `Dim_Seller_Location[seller_state]` | `Fact_Orders[processing_tier]` | `Fact_Orders[is_delayed_dispatch]`

![Page 2 Visual Preview](figures/pbi_page2_carrier_sla.png)
