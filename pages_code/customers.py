# pages_code/customers.py

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import data as D


def show():
    st.title("👤 Customer Management (CRM)")
    st.caption("156 total customers")

    # ── Add Customer form ──
    with st.expander("➕ Add New Customer"):
        c1, c2 = st.columns(2)
        new_name  = c1.text_input("Full Name")
        new_phone = c2.text_input("Phone Number")
        c3, c4   = st.columns(2)
        new_city  = c3.text_input("City / Village")
        new_remarks = c4.text_input("Remarks")
        if st.button("💾 Save Customer", type="primary"):
            if new_name and new_phone:
                st.success(f"✅ Customer '{new_name}' added! (Connect DB to persist.)")
            else:
                st.error("Name and phone are required.")

    st.divider()

    # ── Search & filters ──
    col_s, col_city, col_lvl = st.columns([3, 2, 2])
    search   = col_s.text_input("🔍 Search", placeholder="Name, phone, city…", label_visibility="collapsed")
    city_f   = col_city.selectbox("City", ["All Cities"] + sorted(D.customers["city"].unique().tolist()),
                                  label_visibility="collapsed")

    df = D.customers.copy()

    # Compute level
    df["level_info"] = df["total_spend"].apply(D.get_level)
    df["Level"]      = df["level_info"].apply(lambda x: f"{x['label']} · {x['tier']}")
    df["total_spend_fmt"] = df["total_spend"].apply(lambda x: f"₨{x:,}")
    df["coupon_fmt"]      = df["coupon"].apply(lambda x: x if x else "—")

    if search:
        mask = (
            df["name"].str.lower().str.contains(search.lower()) |
            df["phone"].str.contains(search) |
            df["city"].str.lower().str.contains(search.lower())
        )
        df = df[mask]
    if city_f != "All Cities":
        df = df[df["city"] == city_f]

    st.dataframe(
        df[["id","name","phone","city","first_purchase","total_spend_fmt","Level","points","coupon_fmt"]].rename(columns={
            "id":"ID","name":"Name","phone":"Phone","city":"City",
            "first_purchase":"First Purchase","total_spend_fmt":"Total Spend",
            "points":"Points","coupon_fmt":"Active Coupon",
        }),
        use_container_width=True, hide_index=True,
    )

    st.caption(f"Showing {len(df)} customers")

    st.divider()

    # ── Customer Detail Viewer ──
    st.subheader("🔎 Customer Detail")
    selected_id = st.selectbox("Select Customer", D.customers["id"].tolist(),
                               format_func=lambda x: D.customers[D.customers["id"]==x]["name"].values[0])
    cust = D.customers[D.customers["id"] == selected_id].iloc[0]
    lv   = D.get_level(cust["total_spend"])

    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Total Spend",     f"₨{cust['total_spend']:,}")
    col_b.metric("Points Balance",  str(cust["points"]))
    col_c.metric("Customer Level",  f"{lv['label']} · {lv['tier']}")

    col_d, col_e = st.columns(2)
    col_d.write(f"**Phone:** {cust['phone']}")
    col_d.write(f"**City:** {cust['city']}")
    col_d.write(f"**First Purchase:** {cust['first_purchase']}")
    col_e.write(f"**Active Coupon:** {cust['coupon'] or 'None'}")

    # Points to next level
    spend_thresholds = [5000,10000,20000,40000,65000,100000]
    current_spend = cust["total_spend"]
    next_threshold = next((t for t in spend_thresholds if t > current_spend), None)
    if next_threshold:
        needed = next_threshold - current_spend
        progress = current_spend / next_threshold
        st.write(f"**Progress to next level:** ₨{needed:,} more needed")
        st.progress(min(progress, 1.0))

    col_wa, col_sms = st.columns(2)
    if col_wa.button("📱 WhatsApp"):
        st.info(f"Would open WhatsApp for {cust['phone']}")
    if col_sms.button("🎟️ Send Coupon"):
        st.success(f"Coupon sent to {cust['name']}!")
