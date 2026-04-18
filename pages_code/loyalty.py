# pages_code/loyalty.py

import streamlit as st
import pandas as pd
import altair as alt
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import data as D


def show():
    st.title("⭐ Loyalty Program")
    st.caption("Points, levels & rewards management")

    col_l, col_r = st.columns(2)

    # ── Level Structure ──
    with col_l:
        st.subheader("🏆 Level Structure")
        levels_df = pd.DataFrame(D.loyalty_levels)
        levels_df["min_spend"] = levels_df["min_spend"].apply(lambda x: f"₨{x:,}")
        levels_df["pts_per_1000"] = levels_df["pts_per_1000"].apply(lambda x: f"{x} pts/₨1,000")
        st.dataframe(
            levels_df.rename(columns={
                "level":"Level","tier":"Tier","min_spend":"Min Spend",
                "pts_per_1000":"Points Earn","customers":"Customers"
            }),
            use_container_width=True, hide_index=True,
        )

        # Level distribution chart
        st.subheader("📊 Customers per Level")
        lvl_chart = pd.DataFrame(D.loyalty_levels)
        bar = alt.Chart(lvl_chart).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
            x=alt.X("tier:N", sort=["Bronze","Silver","Gold","Platinum","Diamond","Elite"],
                    axis=alt.Axis(labelAngle=0)),
            y=alt.Y("customers:Q", title="Customers"),
            color=alt.Color("tier:N", scale=alt.Scale(
                domain=["Bronze","Silver","Gold","Platinum","Diamond","Elite"],
                range=["#cd7f32","#a8a9ad","#d4af37","#e5e4e2","#b9f2ff","#4b0082"]
            )),
            tooltip=["tier","customers","min_spend"],
        ).properties(height=200)
        st.altair_chart(bar, use_container_width=True)

    # ── Top Customers ──
    with col_r:
        st.subheader("👑 Top Customers by Points")
        sorted_custs = D.customers.sort_values("points", ascending=False).copy()
        sorted_custs["level"] = sorted_custs["total_spend"].apply(lambda s: D.get_level(s)["label"])
        max_pts = sorted_custs["points"].max()

        for _, row in sorted_custs.iterrows():
            pct = row["points"] / max_pts
            st.write(f"**{row['name']}** · {row['level']}  —  {row['points']} pts")
            st.progress(pct)

        st.divider()

        # ── Points Calculator ──
        st.subheader("🧮 Points Calculator")
        spend_amt = st.number_input("Enter purchase amount ₨", min_value=0, value=5000, step=500)
        lv = D.get_level(spend_amt)
        # Find pts rate
        rate_map = {"L1":10,"L2":12,"L3":15,"L4":18,"L5":22,"L6":30,"—":0}
        rate = rate_map.get(lv["label"], 0)
        earned = int((spend_amt / 1000) * rate)
        st.metric("Points Earned", str(earned), f"{lv['label']} · {lv['tier']} rate ({rate} pts/₨1,000)")

    st.divider()

    # ── Coupons ──
    st.subheader("🎟️ Active Coupons")
    c1, c2, c3 = st.columns(3)

    with c1:
        st.success("**LOYALTY10 — 10% OFF**\n\nMin spend ₨5,000 · L2+\n\nUsed 34 times")
    with c2:
        st.warning("**GOLD15 — 15% OFF**\n\nMin spend ₨20,000 · L3+\n\nUsed 12 times")
    with c3:
        st.info("**ELITE25 — 25% OFF**\n\nMin spend ₨65,000 · L5+\n\nUsed 4 times")

    st.divider()

    # ── Issue new coupon ──
    with st.expander("➕ Create New Coupon"):
        c_a, c_b = st.columns(2)
        coup_code    = c_a.text_input("Coupon Code")
        coup_disc    = c_b.number_input("Discount %", min_value=1, max_value=100, value=10)
        c_c, c_d    = st.columns(2)
        coup_min     = c_c.number_input("Min Spend ₨", min_value=0, value=5000)
        coup_level   = c_d.selectbox("Min Level Required", ["L1","L2","L3","L4","L5","L6"])
        if st.button("💾 Create Coupon", type="primary"):
            if coup_code:
                st.success(f"✅ Coupon **{coup_code}** created — {coup_disc}% off, min ₨{coup_min:,}")
            else:
                st.error("Coupon code is required.")
