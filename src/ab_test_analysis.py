# ============================================================
# Project:  Australian E-commerce A/B Testing Analysis
# File:     src/ab_test_analysis.py
# Purpose:  Production script for statistical hypothesis testing
# Author:   Seakleng Ren
# Date:     April 2026
# ============================================================

import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.filterwarnings("ignore")

# ============================================================
# CONFIGURATION
# ============================================================
DATA_PATH    = "data/australian_ecommerce_ab_test_sample.csv"
OUTPUT_PATH  = "outputs/"
VISUALS_PATH = "visuals/"
ALPHA        = 0.05  # Significance level

os.makedirs(OUTPUT_PATH, exist_ok=True)
os.makedirs(VISUALS_PATH, exist_ok=True)

# ============================================================
# STEP 1: LOAD & VALIDATE DATA
# ============================================================
def load_data(path):
    df = pd.read_csv(path, parse_dates=["date"])
    print("=" * 60)
    print("STEP 1: DATA LOADED")
    print("=" * 60)
    print(f"  Rows         : {df.shape[0]:,}")
    print(f"  Columns      : {df.shape[1]}")
    print(f"  Date Range   : {df['date'].min().date()} to {df['date'].max().date()}")
    print(f"  Missing Values: {df.isnull().sum().sum()}")
    print(f"  Test Groups  :\n{df['test_group'].value_counts().to_string()}")
    return df

# ============================================================
# STEP 2: OVERALL SUMMARY
# ============================================================
def overall_summary(df):
    print("\n" + "=" * 60)
    print("STEP 2: OVERALL TEST GROUP SUMMARY")
    print("=" * 60)
    summary = df.groupby("test_group").agg(
        sessions          = ("session_id",      "count"),
        conversions       = ("converted",        "sum"),
        conversion_rate   = ("converted",        "mean"),
        avg_revenue       = ("revenue_aud",      "mean"),
        total_revenue     = ("revenue_aud",      "sum"),
        avg_time_on_page  = ("time_on_page_sec", "mean"),
        avg_cart_value    = ("cart_value_aud",   "mean")
    ).reset_index()
    summary["conversion_rate_pct"] = (summary["conversion_rate"] * 100).round(2)
    summary["avg_revenue"]         = summary["avg_revenue"].round(2)
    summary["total_revenue"]       = summary["total_revenue"].round(2)
    summary["avg_time_on_page"]    = summary["avg_time_on_page"].round(1)
    summary["avg_cart_value"]      = summary["avg_cart_value"].round(2)
    print(summary[[
        "test_group", "sessions", "conversions",
        "conversion_rate_pct", "avg_revenue",
        "total_revenue", "avg_time_on_page"
    ]].to_string(index=False))
    summary.to_csv(f"{OUTPUT_PATH}ab_test_results_summary.csv", index=False)
    return summary

# ============================================================
# STEP 3: STATISTICAL SIGNIFICANCE TESTING
# ============================================================
def run_hypothesis_test(df):
    print("\n" + "=" * 60)
    print("STEP 3: STATISTICAL SIGNIFICANCE TESTING (Z-TEST)")
    print("=" * 60)
    control   = df[df["test_group"] == "Control"]
    treatment = df[df["test_group"] == "Treatment"]

    n_c, n_t       = len(control), len(treatment)
    conv_c, conv_t = control["converted"].sum(), treatment["converted"].sum()
    rate_c, rate_t = conv_c / n_c, conv_t / n_t

    p_pool = (conv_c + conv_t) / (n_c + n_t)
    se     = np.sqrt(p_pool * (1 - p_pool) * (1/n_c + 1/n_t))
    z_stat = (rate_t - rate_c) / se
    p_val  = 2 * (1 - stats.norm.cdf(abs(z_stat)))
    lift   = ((rate_t - rate_c) / rate_c) * 100

    print(f"  Control Rate       : {rate_c*100:.2f}%")
    print(f"  Treatment Rate     : {rate_t*100:.2f}%")
    print(f"  Absolute Lift      : +{(rate_t - rate_c)*100:.2f}%")
    print(f"  Relative Lift      : +{lift:.1f}%")
    print(f"  Z-Statistic        : {z_stat:.4f}")
    print(f"  P-Value            : {p_val:.4f}")
    print(f"  Significant (a=0.05): {'YES ✅' if p_val < ALPHA else 'NO ❌'}")
    return rate_c, rate_t, z_stat, p_val

# ============================================================
# STEP 4: SEGMENT ANALYSIS
# ============================================================
def segment_analysis(df):
    print("\n" + "=" * 60)
    print("STEP 4: SEGMENT ANALYSIS")
    print("=" * 60)

    def segment(group_cols):
        s = df.groupby(group_cols).agg(
            sessions        = ("session_id", "count"),
            conversions     = ("converted",  "sum"),
            conversion_rate = ("converted",  "mean"),
            avg_revenue     = ("revenue_aud","mean")
        ).reset_index()
        s["conversion_rate"] = (s["conversion_rate"] * 100).round(2)
        s["avg_revenue"]     = s["avg_revenue"].round(2)
        return s

    device  = segment(["test_group", "device_type"])
    state   = segment(["test_group", "state"])
    traffic = segment(["test_group", "traffic_source"])

    print("\nBy Device Type:")
    print(device.to_string(index=False))
    print("\nBy State:")
    print(state.to_string(index=False))
    print("\nBy Traffic Source:")
    print(traffic.to_string(index=False))

    device.to_csv(f"{OUTPUT_PATH}ab_test_device_summary.csv",  index=False)
    state.to_csv(f"{OUTPUT_PATH}ab_test_state_summary.csv",    index=False)
    traffic.to_csv(f"{OUTPUT_PATH}ab_test_traffic_summary.csv",index=False)
    return device, state, traffic

# ============================================================
# STEP 5: VISUALISATIONS
# ============================================================
def create_visuals(df, summary, state, device):
    print("\n" + "=" * 60)
    print("STEP 5: GENERATING VISUALS")
    print("=" * 60)
    palette = {"Control": "#4C72B0", "Treatment": "#DD8452"}

    # --- Plot 1: Conversion Rate ---
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(summary["test_group"], summary["conversion_rate_pct"],
                  color=[palette["Control"], palette["Treatment"]],
                  width=0.4, edgecolor="white")
    for bar, val in zip(bars, summary["conversion_rate_pct"]):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                f"{val}%", ha="center", fontweight="bold", fontsize=12)
    ax.set_title("Conversion Rate: Control vs Treatment\nAustralian E-commerce A/B Test (June–July 2025)",
                 fontsize=13, fontweight="bold", pad=15)
    ax.set_ylabel("Conversion Rate (%)")
    ax.set_ylim(0, 14)
    plt.tight_layout()
    plt.savefig(f"{VISUALS_PATH}conversion_rate_comparison.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✅ conversion_rate_comparison.png")

    # --- Plot 2: Revenue Per Session ---
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(summary["test_group"], summary["avg_revenue"],
                  color=[palette["Control"], palette["Treatment"]],
                  width=0.4, edgecolor="white")
    for bar, val in zip(bars, summary["avg_revenue"]):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                f"${val:.2f}", ha="center", fontweight="bold", fontsize=12)
    ax.set_title("Average Revenue Per Session (AUD)\nControl vs Treatment Group",
                 fontsize=13, fontweight="bold", pad=15)
    ax.set_ylabel("Avg Revenue per Session (AUD)")
    ax.set_ylim(0, 15)
    plt.tight_layout()
    plt.savefig(f"{VISUALS_PATH}revenue_per_session.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✅ revenue_per_session.png")

    # --- Plot 3: State Conversion ---
    state_pivot = state.pivot(index="state", columns="test_group",
                              values="conversion_rate").reset_index()
    state_pivot = state_pivot.sort_values("Treatment", ascending=False)
    x, width = np.arange(len(state_pivot)), 0.35
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(x - width/2, state_pivot["Control"],   width, label="Control",   color=palette["Control"],   edgecolor="white")
    ax.bar(x + width/2, state_pivot["Treatment"], width, label="Treatment", color=palette["Treatment"], edgecolor="white")
    ax.set_title("Conversion Rate by Australian State\nControl vs Treatment Group",
                 fontsize=13, fontweight="bold", pad=15)
    ax.set_ylabel("Conversion Rate (%)")
    ax.set_xticks(x)
    ax.set_xticklabels(state_pivot["state"])
    ax.legend()
    plt.tight_layout()
    plt.savefig(f"{VISUALS_PATH}state_conversion_rates.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✅ state_conversion_rates.png")

    # --- Plot 4: Device Conversion ---
    device_pivot = device.pivot(index="device_type", columns="test_group",
                                values="conversion_rate").reset_index()
    x = np.arange(len(device_pivot))
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(x - width/2, device_pivot["Control"],   width, label="Control",   color=palette["Control"],   edgecolor="white")
    ax.bar(x + width/2, device_pivot["Treatment"], width, label="Treatment", color=palette["Treatment"], edgecolor="white")
    ax.set_title("Conversion Rate by Device Type\nControl vs Treatment Group",
                 fontsize=13, fontweight="bold", pad=15)
    ax.set_ylabel("Conversion Rate (%)")
    ax.set_xticks(x)
    ax.set_xticklabels(device_pivot["device_type"])
    ax.legend()
    plt.tight_layout()
    plt.savefig(f"{VISUALS_PATH}device_conversion_rates.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✅ device_conversion_rates.png")

# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    df      = load_data(DATA_PATH)
    summary = overall_summary(df)
    run_hypothesis_test(df)
    device, state, traffic = segment_analysis(df)
    create_visuals(df, summary, state, device)
    print("\n" + "=" * 60)
    print("🎉 ANALYSIS COMPLETE — All outputs saved.")
    print("=" * 60)
