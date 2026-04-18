# pages_code/warehouse.py

import streamlit as st
import pandas as pd
import altair as alt
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import data as D


def show():
    st.title("📦 Warehouse / Inventory")
    st.caption("Stock management & insights")

    # ── KPIs ──
    k1, k2, k3 = st.columns(3)
    k1.metric("Total Items",      "124",       "12 categories")
    k2.metric("Total Stock Cost", "₨4,80,000", "Avg ₨3,870/item")
    k3.metric("Low Stock Items",  "3",         "Reorder needed", delta_color="inverse")

    st.divider()

    # ── Insights row ──
    col_l, col_r = st.columns(2)

    with col_l:
        st.subheader("🔥 Most Selling (This Week)")
        trending = pd.DataFrame({
            "Product": ["Leather Tote Bag","Silver Bracelet","Travel Duffel","Bluetooth Speaker","Phone Stand"],
            "Sales%":  [90, 72, 60, 48, 35],
        })
        bar = alt.Chart(trending).mark_bar(color="#2d9b5a", cornerRadiusTopRight=4, cornerRadiusBottomRight=4).encode(
            y=alt.Y("Product", sort="-x", axis=alt.Axis(labelLimit=160)),
            x=alt.X("Sales%", title="Sales Index"),
            tooltip=["Product","Sales%"],
        ).properties(height=200)
        st.altair_chart(bar, use_container_width=True)

    with col_r:
        st.subheader("📊 Sales by Category")
        cat_data = pd.DataFrame({
            "Category": ["Bags","Accessories","Electronics","Clothing"],
            "Share":    [45, 28, 18, 9],
        })
        pie = alt.Chart(cat_data).mark_arc(innerRadius=50).encode(
            theta=alt.Theta("Share:Q"),
            color=alt.Color("Category:N", scale=alt.Scale(
                domain=["Bags","Accessories","Electronics","Clothing"],
                range=["#2d9b5a","#1a4a8c","#c47a1a","#b83232"]
            )),
            tooltip=["Category","Share"],
        ).properties(height=200)
        st.altair_chart(pie, use_container_width=True)

    st.divider()

    # ── Inventory Table ──
    st.subheader("📋 Stock List")

    col_search, col_cat, col_brand = st.columns([3,2,2])
    search = col_search.text_input("🔍 Search SKU / Product / Brand", label_visibility="collapsed",
                                   placeholder="Search SKU, product, brand…")
    cat_filter = col_cat.selectbox("Category", ["All Categories"] + sorted(D.products["category"].unique().tolist()),
                                   label_visibility="collapsed")
    brand_filter = col_brand.selectbox("Brand", ["All Brands"] + sorted(D.products["brand"].unique().tolist()),
                                       label_visibility="collapsed")

    df = D.products.copy()
    if search:
        mask = (
            df["name"].str.lower().str.contains(search.lower()) |
            df["sku"].str.lower().str.contains(search.lower()) |
            df["brand"].str.lower().str.contains(search.lower())
        )
        df = df[mask]
    if cat_filter != "All Categories":
        df = df[df["category"] == cat_filter]
    if brand_filter != "All Brands":
        df = df[df["brand"] == brand_filter]

    df["Status"] = df.apply(lambda r:
        "🔴 Out of Stock" if r["qty"] == 0 else
        ("🟡 Low Stock" if r["qty"] <= r["reorder"] else "🟢 OK"), axis=1)
    df["Profit/Item"] = df["sale"] - df["buy"]
    df["Stock Worth"] = (df["buy"] * df["qty"]).apply(lambda x: f"₨{x:,}")
    df["buy"] = df["buy"].apply(lambda x: f"₨{x:,}")
    df["sale"] = df["sale"].apply(lambda x: f"₨{x:,}")

    st.dataframe(
        df[["sku","name","brand","category","buy","sale","qty","reorder","Status","Stock Worth"]].rename(columns={
            "sku":"SKU","name":"Product","brand":"Brand","category":"Category",
            "buy":"Purchase ₨","sale":"Sale ₨","qty":"Qty","reorder":"Reorder At",
        }),
        use_container_width=True, hide_index=True,
    )

    st.caption(f"Showing {len(df)} of {len(D.products)} items")

    # ── Add Item form (expandable) ──
    with st.expander("➕ Add New Item"):
        c1, c2 = st.columns(2)
        new_name  = c1.text_input("Product Name")
        new_brand = c2.text_input("Brand")
        c3, c4   = st.columns(2)
        new_cat   = c3.selectbox("Category", ["Bags","Accessories","Electronics","Clothing"])
        new_sku   = c4.text_input("SKU (auto if blank)")
        c5, c6, c7 = st.columns(3)
        new_buy   = c5.number_input("Purchase Price ₨", min_value=0, value=0)
        new_sale  = c6.number_input("Sale Price ₨",     min_value=0, value=0)
        new_qty   = c7.number_input("Qty",              min_value=0, value=0)
        if st.button("💾 Save Item", type="primary"):
            if new_name:
                st.success(f"✅ '{new_name}' added! (Connect to a database to persist.)")
            else:
                st.error("Please enter a product name.")
