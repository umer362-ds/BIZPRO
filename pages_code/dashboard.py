# pages_code/dashboard.py

import streamlit as st
import pandas as pd
import altair as alt
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import data as D


def show():
    st.title("📊 Dashboard")
    st.caption("Saturday, Apr 18, 2026 · Islamabad")

    # ── KPI Row 1 ──
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Today's Sales",     "₨47,850",  "↑ 12% vs yesterday")
    k2.metric("Today Cash",         "₨31,200",  "↑ 8%")
    k3.metric("Bank Transfer",      "₨16,650",  "65% of target")
    k4.metric("Today Expenses",     "₨4,200",   "↑ 5% overspend", delta_color="inverse")

    # ── KPI Row 2 ──
    k5, k6, k7, k8 = st.columns(4)
    k5.metric("This Month Sales",   "₨8,20,000","↑ 18% vs last month")
    k6.metric("Today Customers",    "34",        "22 repeat · 12 new")
    k7.metric("Pending Payments",   "₨12,400",  "5 dues pending",   delta_color="inverse")
    k8.metric("Sale Returns",       "₨1,800",   "2 items today",    delta_color="inverse")

    st.divider()

    # ── Charts ──
    col_l, col_r = st.columns(2)

    with col_l:
        st.subheader("Daily Revenue — This Week")
        daily_df = pd.DataFrame({
            "Day":    ["Mon","Tue","Wed","Thu","Fri","Sat"],
            "Revenue":[28000,35000,22000,41000,38000,47850],
        })
        chart = alt.Chart(daily_df).mark_bar(
            cornerRadiusTopLeft=4, cornerRadiusTopRight=4, color="#2d9b5a"
        ).encode(
            x=alt.X("Day", sort=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Revenue", title="₨"),
            tooltip=["Day", "Revenue"],
        ).properties(height=200)
        st.altair_chart(chart, use_container_width=True)

    with col_r:
        st.subheader("Monthly Revenue — 2026")
        monthly_df = pd.DataFrame({
            "Month":   ["Jan","Feb","Mar","Apr"],
            "Revenue": [620000,540000,710000,820000],
        })
        chart2 = alt.Chart(monthly_df).mark_bar(
            cornerRadiusTopLeft=4, cornerRadiusTopRight=4, color="#1a5c3a"
        ).encode(
            x=alt.X("Month", sort=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("Revenue", title="₨"),
            tooltip=["Month","Revenue"],
        ).properties(height=200)
        st.altair_chart(chart2, use_container_width=True)

    st.divider()

    # ── Trending + Low Stock ──
    col_t, col_s = st.columns(2)

    with col_t:
        st.subheader("🔥 Trending Items Today")
        trending = pd.DataFrame({
            "Product": ["Leather Tote Bag","Bluetooth Speaker","Silver Bracelet","Canvas Backpack","Travel Duffel"],
            "Sold":    [82, 68, 54, 41, 35],
        })
        bar = alt.Chart(trending).mark_bar(color="#4ecb82", cornerRadiusTopRight=4, cornerRadiusBottomRight=4).encode(
            y=alt.Y("Product", sort="-x", axis=alt.Axis(labelLimit=160)),
            x=alt.X("Sold", title="Units Sold"),
            tooltip=["Product","Sold"],
        ).properties(height=180)
        st.altair_chart(bar, use_container_width=True)

    with col_s:
        st.subheader("⚠️ Low Stock Alerts")
        low_stock = D.products[D.products["qty"] <= D.products["reorder"]].copy()
        low_stock["Status"] = low_stock["qty"].apply(lambda q: "🔴 Out of Stock" if q == 0 else "🟡 Low Stock")
        st.dataframe(
            low_stock[["sku","name","qty","reorder","Status"]].rename(columns={
                "sku":"SKU","name":"Product","qty":"Qty","reorder":"Reorder At"
            }),
            use_container_width=True, hide_index=True,
        )

    st.divider()

    # ── Recent Transactions ──
    st.subheader("🧾 Recent Transactions")
    txn_display = D.transactions.copy()
    txn_display["amount"] = txn_display["amount"].apply(lambda x: f"₨{x:,}")
    txn_display["status"] = txn_display["status"].apply(
        lambda s: "✅ Paid" if s == "Paid" else "⏳ Pending"
    )
    st.dataframe(
        txn_display.rename(columns={
            "invoice":"Invoice","customer":"Customer","items":"Items",
            "amount":"Amount","method":"Method","status":"Status"
        }),
        use_container_width=True, hide_index=True,
    )
