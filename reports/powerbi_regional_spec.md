# Power BI Page 3 Specification: Regional Logistics & Geographic Corridors
**Project 1: E-commerce Delivery & Logistics Performance Analysis**  
**Owner**: Akhila Nair (`akhila-nair2005`) | **Branch**: `feature/akhila-regional-logistics-dashboard`

---

## 1. Visual Scope & Geographic Findings
Examines destination-state reliability across all 27 Brazilian UFs (`N >= 20` guardrail for comparative tables) and top origin-to-destination interstate corridors (`N >= 100`).

## 2. Dashboard Page 3 Visual Layout (`pbi_page3_regional_corridors.png`)
1. **KPI Comparison Cards (Intrastate vs. Interstate)**:
   * **Intrastate** (`n=34,639`): **93.93% OTD**, `6.56d` median (`7.95d` avg) duration, `R$ 15.45` avg freight, `4.26` rating.
   * **Interstate** (`n=61,642`): **90.72% OTD**, `12.80d` median (`15.16d` avg) duration, `R$ 26.90` avg freight, `4.10` rating.
2. **Chart A — Macro-Region On-Time Delivery Performance**:
   * **South** (`n=13,773`): `92.93%` OTD | **Southeast** (`n=66,073`): `92.54%` OTD | **Center-West** (`n=5,610`): `92.01%` OTD | **North** (`n=1,794`): `90.19%` OTD | **Northeast** (`n=9,031`): **85.66% OTD** (`20.01d` avg duration).
3. **Chart B — High-Volume Inter-State Corridors Matrix (`SP -> RJ` vs. Neighbors)**:
   * `SP -> SP` (`n=30,688`): **6.22% delayed** (`7.95d` avg)
   * `SP -> RJ` (`n=8,143`): **15.52% delayed** (`16.30d` avg, `1,264` late — flagship congestion corridor)
   * `SP -> MG` (`n=7,426`): **6.36% delayed** (`12.37d` avg)
   * `SP -> BA` (`n=2,305`): **14.97% delayed** (`19.82d` avg)
   * `SP -> ES` (`n=1,456`): **14.22% delayed** (`15.81d` avg)
4. **Controlled Origin Check**: Within the `300–600 km` distance band from SP sellers, `SP -> RJ` exhibits `15.0%` late rate (`n=6,572`) vs `6.5%` for `SP -> MG` (`n=5,018`).

## 3. Page Slicers & Caveats
* Slicers: `Dim_Customer_Location[customer_macro_region]`, `Dim_Customer_Location[customer_state]`, `Dim_Seller_Location[seller_state]`.
* Caveat: Distance bands use ZIP-prefix great-circle centroids (`0.5%` unmatched geocodes).

![Page 3 Visual Preview](figures/pbi_page3_regional_corridors.png)
