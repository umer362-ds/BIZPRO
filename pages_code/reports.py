# pages_code/reports.py

import streamlit as st
import pandas as pd
import altair as alt
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import data as D


def show():
    st.title("📑 Reports & Analytics")
    st.caption("Business performance overview")

    tab1, tab2, tab3 = st.tabs(["📊 Sales Report", "📈 Overall", "📦 Stock Report"])

    # ── Tab 1: Sales Report ──
    with tab1:
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Today Orders",   "34",       "+12% vs avg")
        k2.metric("Today Revenue",  "₨47,850",  "+8%")
        k3.metric("Today Profit",   "₨14,200",  "29.7% margin")
        k4.metric("Monthly Profit", "₨1,40,000","↑ 18%")

        st.divider()

        # Date filter
        col_d1, col_d2, col_cust = st.columns(3)
        date_from = col_d1.date_input("From", label_visibility="visible")
        date_to   = col_d2.date_input("To",   label_visibility="visible")
        cust_filter = col_cust.text_input("Filter by customer", placeholder="Customer name…")

        df = D.sales_report.copy()
        if cust_filter:
            df = df[df["customer"].str.lower().str.contains(cust_filter.lower())]

        df["sale"]   = df["sale"].apply(lambda x: f"₨{x:,}")
        df["profit"] = df["profit"].apply(lambda x: f"₨{x:,}")
        df["margin"] = df["margin"].apply(lambda x: f"{x}%")

        st.dataframe(
            df.rename(columns={
                "invoice":"Invoice","date":"Date","customer":"Customer",
                "product":"Product","sale":"Sale ₨","profit":"Profit ₨","margin":"Margin%"
            }),
            use_container_width=True, hide_index=True,
        )

        if st.button("⬇️ Export to CSV"):
            st.download_button(
                "Download CSV", data=D.sales_report.to_csv(index=False),
                file_name="sales_report.csv", mime="text/csv"
            )

    # ── Tab 2: Overall ──
    with tab2:
        k1, k2, k3 = st.columns(3)
        k1.metric("Total Sales (Month)", "₨8,20,000","Target ₨10,00,000")
        k2.metric("Total Expenses",      "₨1,20,000","↑ 5% overspend", delta_color="inverse")
        k3.metric("Stock Purchases",     "₨3,60,000","48 SKUs restocked")
        k4, k5, k6 = st.columns(3)
        k4.metric("Gross Profit",        "₨1,40,000","17% margin")
        k5.metric("Net Profit",          "₨20,000",  "Profitable ✓")
        k6.metric("Avg Daily Sales",     "₨27,333",  "30-day average")

        st.divider()
        col_l, col_r = st.columns(2)

        with col_l:
            st.subheader("Revenue vs Target")
            target_df = pd.DataFrame({
                "Week":    ["W1","W2","W3","W4","W1","W2","W3","W4"],
                "Amount":  [210000,185000,220000,205000, 200000,200000,200000,200000],
                "Type":    ["Revenue"]*4 + ["Target"]*4,
            })
            chart = alt.Chart(target_df).mark_bar(cornerRadiusTopLeft=3, cornerRadiusTopRight=3).encode(
                x=alt.X("Week:N", sort=None),
                y=alt.Y("Amount:Q", title="₨"),
                color=alt.Color("Type:N", scale=alt.Scale(
                    domain=["Revenue","Target"], range=["#2d9b5a","#d0cdc8"]
                )),
                xOffset="Type:N",
                tooltip=["Week","Type","Amount"],
            ).properties(height=220)
            st.altair_chart(chart, use_container_width=True)

        with col_r:
            st.subheader("Profit vs Expenses")
            pnl_df = pd.DataFrame({
                "Week":   ["W1","W2","W3","W4","W1","W2","W3","W4"],
                "Amount": [42000,38000,55000,45000, 12000,14000,11000,15000],
                "Type":   ["Profit"]*4 + ["Expenses"]*4,
            })
            chart2 = alt.Chart(pnl_df).mark_bar(cornerRadiusTopLeft=3, cornerRadiusTopRight=3).encode(
                x=alt.X("Week:N", sort=None),
                y=alt.Y("Amount:Q", title="₨"),
                color=alt.Color("Type:N", scale=alt.Scale(
                    domain=["Profit","Expenses"], range=["#2d9b5a","#e07070"]
                )),
                xOffset="Type:N",
                tooltip=["Week","Type","Amount"],
            ).properties(height=220)
            st.altair_chart(chart2, use_container_width=True)

        # Customer growth
        st.subheader("Customer Growth — New vs Repeat")
        growth_df = pd.DataFrame({
            "Month": ["Jan","Feb","Mar","Apr","Jan","Feb","Mar","Apr"],
            "Count": [12,15,18,22, 48,52,58,68],
            "Type":  ["New"]*4 + ["Repeat"]*4,
        })
        line = alt.Chart(growth_df).mark_line(point=True).encode(
            x=alt.X("Month:N", sort=None),
            y=alt.Y("Count:Q"),
            color=alt.Color("Type:N", scale=alt.Scale(
                domain=["New","Repeat"], range=["#1a4a8c","#2d9b5a"]
            )),
            tooltip=["Month","Type","Count"],
        ).properties(height=180)
        st.altair_chart(line, use_container_width=True)

    # ── Tab 3: Stock Report ──
    with tab3:
        k1, k2 = st.columns(2)
        k1.metric("Total Quantity",  "1,248 units")
        k2.metric("Total Stock Worth","₨4,80,000")

        st.divider()
        stock_df = D.products.copy()
        stock_df["worth"] = stock_df["buy"] * stock_df["qty"]
        stock_df["buy"]   = stock_df["buy"].apply(lambda x: f"₨{x:,}")
        stock_df["sale"]  = stock_df["sale"].apply(lambda x: f"₨{x:,}")
        stock_df["worth"] = stock_df["worth"].apply(lambda x: f"₨{x:,}")

        st.dataframe(
            stock_df[["sku","name","brand","qty","buy","sale","category","worth"]].rename(columns={
                "sku":"SKU","name":"Product","brand":"Brand","qty":"Qty",
                "buy":"Purchase ₨","sale":"Sale ₨","category":"Category","worth":"Stock Worth",
            }),
            use_container_width=True, hide_index=True,
        )

        if st.button("⬇️ Export Stock Report"):
            st.download_button(
                "Download CSV", data=D.products.to_csv(index=False),
                file_name="stock_report.csv", mime="text/csv"
            )
