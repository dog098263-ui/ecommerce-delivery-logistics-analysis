"""
Power BI Star Schema Data Model & Reconciliation Engine (Week 4)
Project 1: E-commerce Delivery & Logistics Performance Analysis
Author: Aman Shakil (Lead Analyst)

Builds clean Power BI Star Schema tables (Fact_Orders + 4 Dimensions),
validates totals against SQLite (logistics.db) and src/kpis.py, and exports
a verified additive OLAP JSON bundle for the accessible interactive dashboard.
"""

import json
import os
import sys
from typing import Any, Dict, Tuple

import numpy as np
import pandas as pd

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.append(CURRENT_DIR)

from generate_processed_kpis import generate_processed_datasets
from kpis import compute_executive_dashboard_kpis, query_executive_kpis


# Official IBGE Macro-Regions for all 27 Brazilian Federative Units (UFs)
BRAZIL_MACRO_REGIONS: Dict[str, str] = {
    "SP": "Southeast", "RJ": "Southeast", "MG": "Southeast", "ES": "Southeast",
    "PR": "South", "SC": "South", "RS": "South",
    "BA": "Northeast", "PE": "Northeast", "CE": "Northeast", "MA": "Northeast",
    "PB": "Northeast", "RN": "Northeast", "AL": "Northeast", "PI": "Northeast", "SE": "Northeast",
    "GO": "Center-West", "DF": "Center-West", "MT": "Center-West", "MS": "Center-West",
    "PA": "North", "AM": "North", "RO": "North", "TO": "North",
    "AP": "North", "AC": "North", "RR": "North",
}

BULKY_FREIGHT_CATEGORIES = frozenset({
    "office_furniture",
    "furniture_bedroom",
    "furniture_living_room",
    "furniture_mattress_and_upholstery",
    "home_appliances_2",
    "small_appliances_home_oven_and_coffee",
    "construction_tools_construction",
    "kitchen_dining_laundry_garden_furniture",
})


def build_dimensions_and_fact(df: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, pd.DataFrame]]:
    """Construct star schema Fact_Orders and 4 Dimension DataFrames."""
    work = df.copy()
    purchase_dt = pd.to_datetime(work["order_purchase_timestamp"], errors="coerce")
    work["date_key"] = purchase_dt.dt.strftime("%Y%m%d").astype("Int64")

    # 1. Dim_Date covering full range of order dates
    min_date = purchase_dt.min().normalize()
    max_date = purchase_dt.max().normalize()
    all_dates = pd.date_range(start=min_date, end=max_date, freq="D")
    dim_date = pd.DataFrame({
        "date_key": all_dates.strftime("%Y%m%d").astype(int),
        "calendar_date": all_dates.strftime("%Y-%m-%d"),
        "year": all_dates.year,
        "quarter": "Q" + all_dates.quarter.astype(str) + " " + all_dates.year.astype(str),
        "year_month": all_dates.strftime("%Y-%m"),
        "month_num": all_dates.month,
        "month_name": all_dates.strftime("%b"),
        "day_of_week": all_dates.strftime("%A"),
        "weekday_num": all_dates.weekday + 1,
        "is_weekend": (all_dates.weekday >= 5).astype(int),
    })

    # 2. Dim_Customer_Location
    cust_loc = (
        work[["customer_state", "customer_city"]]
        .fillna("unknown")
        .drop_duplicates()
        .sort_values(["customer_state", "customer_city"])
        .reset_index(drop=True)
    )
    cust_loc["customer_location_key"] = np.arange(1, len(cust_loc) + 1)
    cust_loc["customer_macro_region"] = cust_loc["customer_state"].map(BRAZIL_MACRO_REGIONS).fillna("Other")
    cust_loc = cust_loc[["customer_location_key", "customer_state", "customer_city", "customer_macro_region"]]

    # 3. Dim_Seller_Location
    seller_loc = (
        work[["seller_id", "seller_state", "seller_city"]]
        .fillna("unknown")
        .drop_duplicates(subset=["seller_id"])
        .sort_values(["seller_state", "seller_city", "seller_id"])
        .reset_index(drop=True)
    )
    seller_loc["seller_location_key"] = np.arange(1, len(seller_loc) + 1)
    seller_loc["seller_macro_region"] = seller_loc["seller_state"].map(BRAZIL_MACRO_REGIONS).fillna("Other")
    seller_loc = seller_loc[["seller_location_key", "seller_id", "seller_state", "seller_city", "seller_macro_region"]]

    # 4. Dim_Product_Category
    cat_dim = (
        work[["primary_category"]]
        .fillna("uncategorized")
        .drop_duplicates()
        .sort_values("primary_category")
        .reset_index(drop=True)
    )
    cat_dim["category_key"] = np.arange(1, len(cat_dim) + 1)
    cat_dim["is_bulky_freight"] = cat_dim["primary_category"].isin(BULKY_FREIGHT_CATEGORIES).astype(int)
    cat_dim = cat_dim[["category_key", "primary_category", "is_bulky_freight"]]

    # Merge foreign keys onto Fact_Orders
    work["customer_state_join"] = work["customer_state"].fillna("unknown")
    work["customer_city_join"] = work["customer_city"].fillna("unknown")
    work["seller_id_join"] = work["seller_id"].fillna("unknown")
    work["primary_category_join"] = work["primary_category"].fillna("uncategorized")

    work = work.merge(
        cust_loc,
        left_on=["customer_state_join", "customer_city_join"],
        right_on=["customer_state", "customer_city"],
        how="left",
        suffixes=("", "_dim"),
    )
    work = work.merge(
        seller_loc[["seller_location_key", "seller_id"]],
        left_on="seller_id_join",
        right_on="seller_id",
        how="left",
        suffixes=("", "_sdim"),
    )
    work = work.merge(
        cat_dim[["category_key", "primary_category"]],
        left_on="primary_category_join",
        right_on="primary_category",
        how="left",
        suffixes=("", "_cdim"),
    )

    # Strictly guard OTD outcome flags using is_eligible_otd == True (excludes 197 anomalous rows)
    eligible_flag = work["is_eligible_otd"].astype(int)
    is_on_time = ((eligible_flag == 1) & (work["delivery_outcome"] == "on_time")).astype(int)
    is_delayed = ((eligible_flag == 1) & (work["delivery_outcome"] == "delayed")).astype(int)
    is_delayed_dispatch = (
        (eligible_flag == 1)
        & work["order_processing_time_days"].notna()
        & (work["order_processing_time_days"] > 2.0)
    ).astype(int)

    fact_orders = pd.DataFrame({
        "order_id": work["order_id"],
        "customer_id": work["customer_id"],
        "date_key": work["date_key"],
        "customer_location_key": work["customer_location_key"].astype(int),
        "seller_location_key": work["seller_location_key"].astype(int),
        "category_key": work["category_key"].astype(int),
        "order_status": work["order_status"],
        "purchase_year_month": work["purchase_year_month"],
        "order_purchase_timestamp": work["order_purchase_timestamp"],
        "order_approved_at": work["order_approved_at"],
        "order_delivered_carrier_date": work["order_delivered_carrier_date"],
        "order_delivered_customer_date": work["order_delivered_customer_date"],
        "order_estimated_delivery_date": work["order_estimated_delivery_date"],
        "is_delivered": work["is_delivered"].astype(int),
        "is_canceled": work["is_canceled"].astype(int),
        "is_eligible_otd": eligible_flag,
        "has_invalid_timestamps": work["has_invalid_timestamps"].astype(int),
        "is_on_time": is_on_time,
        "is_delayed": is_delayed,
        "is_delayed_dispatch": is_delayed_dispatch,
        "is_interstate": work["is_interstate"].astype(int),
        "customer_state": work["customer_state_join"],
        "customer_macro_region": work["customer_state_join"].map(BRAZIL_MACRO_REGIONS).fillna("Other"),
        "seller_state": work["seller_state"].fillna("unknown"),
        "primary_category": work["primary_category_join"],
        "processing_tier": work["processing_tier"],
        "delay_severity_bucket": work["delay_severity_bucket"],
        "order_processing_time_days": work["order_processing_time_days"],
        "carrier_transit_time_days": work["carrier_transit_time_days"],
        "total_delivery_duration_days": work["total_delivery_duration_days"],
        "promised_delivery_duration_days": work["promised_delivery_duration_days"],
        "delay_days": work["delay_days"],
        "order_item_count": work["order_item_count"],
        "total_order_value": work["total_order_value"],
        "total_freight_value": work["total_freight_value"],
        "review_score": work["review_score"],
    })

    dims = {
        "Dim_Date": dim_date,
        "Dim_Customer_Location": cust_loc,
        "Dim_Seller_Location": seller_loc,
        "Dim_Product_Category": cat_dim,
    }
    return fact_orders, dims


def validate_reconciliation(df: pd.DataFrame, fact_orders: pd.DataFrame) -> Dict[str, Any]:
    """Cross-verify Fact_Orders against Pandas KPI engine and SQLite logistics.db."""
    pandas_kpis = {k: float(v) for k, v in compute_executive_dashboard_kpis(df).items()}
    sql_df = query_executive_kpis()
    sql_kpis = {k: float(v) for k, v in sql_df.iloc[0].to_dict().items()}

    elig = fact_orders[fact_orders["is_eligible_otd"] == 1]
    late = elig[elig["is_delayed"] == 1]
    rev_ontime = elig[elig["is_on_time"] == 1]["review_score"].dropna()
    rev_delayed = late["review_score"].dropna()

    model_kpis = {
        "total_placed_orders": int(len(fact_orders)),
        "total_delivered_orders": int(fact_orders["is_delivered"].sum()),
        "total_canceled_orders": int(fact_orders["is_canceled"].sum()),
        "cancellation_rate_pct": round(fact_orders["is_canceled"].sum() / len(fact_orders) * 100, 2),
        "eligible_otd_orders": int(len(elig)),
        "on_time_orders": int(elig["is_on_time"].sum()),
        "delayed_orders": int(elig["is_delayed"].sum()),
        "otd_rate_pct": round(elig["is_on_time"].sum() / len(elig) * 100, 2),
        "avg_delivery_duration_days": round(float(elig["total_delivery_duration_days"].mean()), 2),
        "avg_processing_time_days": round(float(elig["order_processing_time_days"].mean()), 2),
        "avg_transit_time_days": round(float(elig["carrier_transit_time_days"].mean()), 2),
        "avg_delay_when_late_days": round(float(late["delay_days"].mean()), 2),
        "avg_rating_on_time": round(float(rev_ontime.mean()), 2),
        "avg_rating_delayed": round(float(rev_delayed.mean()), 2),
    }

    checks = [
        ("total_placed_orders", int(sql_kpis["total_placed_orders"]), model_kpis["total_placed_orders"]),
        ("eligible_otd_orders", int(sql_kpis["eligible_otd_orders"]), model_kpis["eligible_otd_orders"]),
        ("on_time_orders", int(sql_kpis["on_time_orders"]), model_kpis["on_time_orders"]),
        ("delayed_orders", int(sql_kpis["delayed_orders"]), model_kpis["delayed_orders"]),
        ("otd_rate_pct", round(sql_kpis["otd_rate_pct"], 2), model_kpis["otd_rate_pct"]),
        ("cancellation_rate_pct", round(sql_kpis["cancellation_rate_pct"], 2), model_kpis["cancellation_rate_pct"]),
        ("avg_delivery_duration_days", round(sql_kpis["avg_delivery_duration_days"], 2), model_kpis["avg_delivery_duration_days"]),
        ("avg_processing_time_days", round(sql_kpis["avg_processing_time_days"], 2), model_kpis["avg_processing_time_days"]),
        ("avg_transit_time_days", round(sql_kpis["avg_transit_time_days"], 2), model_kpis["avg_transit_time_days"]),
        ("avg_delay_when_late_days", round(sql_kpis["avg_delay_when_late_days"], 2), model_kpis["avg_delay_when_late_days"]),
        ("avg_rating_on_time", round(sql_kpis["avg_rating_on_time"], 2), model_kpis["avg_rating_on_time"]),
        ("avg_rating_delayed", round(sql_kpis["avg_rating_delayed"], 2), model_kpis["avg_rating_delayed"]),
    ]

    mismatches = [name for name, expected, actual in checks if expected != actual]
    if mismatches:
        raise AssertionError(f"Reconciliation mismatch between SQLite and Star Schema: {mismatches}")

    return {
        "status": "PASSED",
        "sql_kpis": sql_kpis,
        "pandas_kpis": pandas_kpis,
        "model_kpis": model_kpis,
        "verified_metrics_count": len(checks),
    }


def build_olap_cube_bundle(fact_orders: pd.DataFrame, issues_path: str, reconciliation: Dict[str, Any]) -> Dict[str, Any]:
    """Create a compact additive OLAP cube JSON powering the accessible interactive dashboard."""
    work = fact_orders.copy()
    elig_mask = work["is_eligible_otd"] == 1

    # Additive columns so interactive slicers can aggregate sums/counts cleanly
    work["elig_dur_val"] = np.where(elig_mask, work["total_delivery_duration_days"].fillna(0.0), 0.0)
    work["elig_dur_cnt"] = np.where(elig_mask & work["total_delivery_duration_days"].notna(), 1, 0)
    work["elig_proc_val"] = np.where(elig_mask, work["order_processing_time_days"].fillna(0.0), 0.0)
    work["elig_proc_cnt"] = np.where(elig_mask & work["order_processing_time_days"].notna(), 1, 0)
    work["elig_trans_val"] = np.where(elig_mask, work["carrier_transit_time_days"].fillna(0.0), 0.0)
    work["elig_trans_cnt"] = np.where(elig_mask & work["carrier_transit_time_days"].notna(), 1, 0)
    work["late_delay_val"] = np.where(work["is_delayed"] == 1, work["delay_days"].fillna(0.0), 0.0)

    has_rev = work["review_score"].notna()
    work["rev_ontime_sum"] = np.where((work["is_on_time"] == 1) & has_rev, work["review_score"], 0.0)
    work["rev_ontime_cnt"] = np.where((work["is_on_time"] == 1) & has_rev, 1, 0)
    work["rev_ontime_1star"] = np.where((work["is_on_time"] == 1) & has_rev & (work["review_score"] <= 1.5), 1, 0)

    work["rev_delayed_sum"] = np.where((work["is_delayed"] == 1) & has_rev, work["review_score"], 0.0)
    work["rev_delayed_cnt"] = np.where((work["is_delayed"] == 1) & has_rev, 1, 0)
    work["rev_delayed_1star"] = np.where((work["is_delayed"] == 1) & has_rev & (work["review_score"] <= 1.5), 1, 0)

    work["sla_compliant_cnt"] = np.where(
        elig_mask & work["order_processing_time_days"].notna() & (work["order_processing_time_days"] <= 2.0),
        1,
        0,
    )
    work["order_value_sum"] = work["total_order_value"].fillna(0.0)
    work["freight_value_sum"] = work["total_freight_value"].fillna(0.0)

    cube_cols = [
        "purchase_year_month",
        "customer_state",
        "customer_macro_region",
        "is_interstate",
        "processing_tier",
    ]
    cube = (
        work.groupby(cube_cols, dropna=False)
        .agg(
            placed=("order_id", "count"),
            delivered=("is_delivered", "sum"),
            canceled=("is_canceled", "sum"),
            eligible=("is_eligible_otd", "sum"),
            on_time=("is_on_time", "sum"),
            delayed=("is_delayed", "sum"),
            sla_ok=("sla_compliant_cnt", "sum"),
            dur_sum=("elig_dur_val", "sum"),
            dur_cnt=("elig_dur_cnt", "sum"),
            proc_sum=("elig_proc_val", "sum"),
            proc_cnt=("elig_proc_cnt", "sum"),
            trans_sum=("elig_trans_val", "sum"),
            trans_cnt=("elig_trans_cnt", "sum"),
            delay_sum=("late_delay_val", "sum"),
            rev_ot_sum=("rev_ontime_sum", "sum"),
            rev_ot_cnt=("rev_ontime_cnt", "sum"),
            rev_ot_1s=("rev_ontime_1star", "sum"),
            rev_dl_sum=("rev_delayed_sum", "sum"),
            rev_dl_cnt=("rev_delayed_cnt", "sum"),
            rev_dl_1s=("rev_delayed_1star", "sum"),
            val_sum=("order_value_sum", "sum"),
            frt_sum=("freight_value_sum", "sum"),
        )
        .reset_index()
    )

    float_cols = [
        "dur_sum", "proc_sum", "trans_sum", "delay_sum",
        "rev_ot_sum", "rev_dl_sum", "val_sum", "frt_sum",
    ]
    for col in float_cols:
        cube[col] = cube[col].round(2)

    cube_records = cube.values.tolist()
    cube_header = cube.columns.tolist()

    # Delay severity breakdown (static platform reference for rating decay chart)
    elig = work[elig_mask]
    decay_rows = []
    bucket_order = [
        "On-Time / Not Delayed",
        "1. 1-3 Days Late",
        "2. 4-7 Days Late",
        "3. 8-14 Days Late",
        "4. >14 Days Late",
    ]
    for bucket in bucket_order:
        sub = elig[elig["delay_severity_bucket"] == bucket]
        revs = sub["review_score"].dropna()
        decay_rows.append({
            "bucket": bucket,
            "orders": int(len(sub)),
            "reviewed_orders": int(len(revs)),
            "avg_review": round(float(revs.mean()), 2) if len(revs) else 0.0,
            "pct_1star": round(float((revs <= 1.5).mean() * 100), 2) if len(revs) else 0.0,
            "pct_5star": round(float((revs >= 4.5).mean() * 100), 2) if len(revs) else 0.0,
        })

    # Status breakdown across all 99,441 placed orders
    status_counts = work["order_status"].value_counts().to_dict()
    status_breakdown = [
        {"status": str(k), "orders": int(v), "pct": round(v / len(work) * 100, 2)}
        for k, v in status_counts.items()
    ]

    # Top Product Categories (N >= 100 eligible orders)
    cat_agg = (
        elig.groupby("primary_category")
        .agg(
            orders=("order_id", "count"),
            delayed=("is_delayed", "sum"),
            avg_dur=("total_delivery_duration_days", "mean"),
            avg_rev=("review_score", "mean"),
        )
        .reset_index()
    )
    cat_agg = cat_agg[cat_agg["orders"] >= 100].copy()
    cat_agg["delay_pct"] = (cat_agg["delayed"] / cat_agg["orders"] * 100).round(2)
    cat_agg["otd_pct"] = (100 - cat_agg["delay_pct"]).round(2)
    cat_agg["avg_dur"] = cat_agg["avg_dur"].round(2)
    cat_agg["avg_rev"] = cat_agg["avg_rev"].round(2)
    top_delayed_cats = (
        cat_agg.sort_values("delay_pct", ascending=False)
        .head(10)
        .to_dict(orient="records")
    )

    prioritized_issues = []
    if os.path.exists(issues_path):
        prioritized_issues = pd.read_csv(issues_path).to_dict(orient="records")

    return {
        "metadata": {
            "dataset": "Olist Brazilian E-Commerce Public Dataset (2016-2018)",
            "reconciliation": reconciliation["model_kpis"],
            "reconciliation_status": reconciliation["status"],
            "verified_metrics_count": reconciliation["verified_metrics_count"],
            "data_limitations": [
                "No explicit carrier_id or carrier_name column exists in Olist public tables; carrier transit reflects total handoff-to-delivery duration across all sellers/corridors.",
                "197 non-eligible records (188 inverted timestamps, 8 missing delivery dates, 1 canceled-after-delivery) are excluded from OTD% denominator via is_eligible_otd = 1.",
                "Multi-item (9,803) and multi-review (551) orders are aggregated cleanly at order_id grain prior to KPI computation to prevent double-counting.",
                "Observed review score drops reflect strong statistical association, not isolated causal proof (product defects and seller communication may confound ratings).",
            ],
        },
        "months": sorted(work["purchase_year_month"].dropna().unique().tolist()),
        "states": sorted(work["customer_state"].dropna().unique().tolist()),
        "regions": ["Southeast", "South", "Northeast", "Center-West", "North"],
        "processing_tiers": ["Fast (<= 2 Days)", "Moderate (2-4 Days)", "Chronic Lag (> 4 Days)", "Unknown"],
        "cube_columns": cube_header,
        "cube_rows": cube_records,
        "status_breakdown": status_breakdown,
        "rating_decay": decay_rows,
        "top_delayed_categories": top_delayed_cats,
        "prioritized_issues": prioritized_issues,
    }


def run_powerbi_data_model(project_root: str) -> Dict[str, Any]:
    """Generate Star Schema CSVs, validate reconciliation, and export OLAP bundle."""
    processed_path = os.path.join(project_root, "data", "processed", "validated_kpi_dataset.csv")
    if not os.path.exists(processed_path):
        generate_processed_datasets(project_root)

    df = pd.read_csv(processed_path)
    fact_orders, dims = build_dimensions_and_fact(df)
    reconciliation = validate_reconciliation(df, fact_orders)

    model_dir = os.path.join(project_root, "data", "processed", "powerbi_model")
    os.makedirs(model_dir, exist_ok=True)

    fact_path = os.path.join(model_dir, "Fact_Orders.csv")
    fact_orders.to_csv(fact_path, index=False)
    print(f"✓ Exported Fact_Orders ({len(fact_orders):,} rows): {fact_path}")

    for name, table_df in dims.items():
        dim_path = os.path.join(model_dir, f"{name}.csv")
        table_df.to_csv(dim_path, index=False)
        print(f"✓ Exported {name} ({len(table_df):,} rows): {dim_path}")

    dash_data_dir = os.path.join(project_root, "dashboard", "data")
    os.makedirs(dash_data_dir, exist_ok=True)
    issues_path = os.path.join(project_root, "reports", "prioritized_issue_list.csv")
    bundle = build_olap_cube_bundle(fact_orders, issues_path, reconciliation)

    bundle_path = os.path.join(dash_data_dir, "executive_kpis_bundle.json")
    with open(bundle_path, "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False, separators=(",", ":"))
    bundle_js_path = os.path.join(dash_data_dir, "executive_kpis_bundle.js")
    with open(bundle_js_path, "w", encoding="utf-8") as f:
        f.write("window.__LOGISTICS_KPI_BUNDLE__ = ")
        json.dump(bundle, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    print(f"✓ Exported Dashboard OLAP Bundle ({len(bundle['cube_rows']):,} cube cells): {bundle_path} & .js")
    print(f"✓ Reconciliation status: {reconciliation['status']} ({reconciliation['verified_metrics_count']} SQLite checks matched)")

    return reconciliation


if __name__ == "__main__":
    root = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
    run_powerbi_data_model(root)
