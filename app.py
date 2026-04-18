import streamlit as st

st.set_page_config(
    page_title="BizPro POS",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ──
st.markdown("""
<style>
    [data-testid="stSidebar"] { background-color: #1a1917; }
    [data-testid="stSidebar"] * { color: #ccc !important; }
    .metric-card {
        background: white;
        border-radius: 12px;
        border: 0.5px solid #e0ddd8;
        padding: 16px;
        margin-bottom: 8px;
    }
    .metric-label { font-size: 11px; color: #9a9894; text-transform: uppercase; letter-spacing: .04em; }
    .metric-value { font-size: 22px; font-weight: 700; color: #1a1917; font-family: monospace; }
    .metric-sub   { font-size: 11px; color: #9a9894; margin-top: 2px; }
    .metric-up    { color: #2d9b5a !important; }
    .metric-down  { color: #b83232 !important; }
    .pill-green  { background:#e8f5ee; color:#1a5c3a; padding:2px 8px; border-radius:20px; font-size:11px; font-weight:500; }
    .pill-amber  { background:#fef3dc; color:#c47a1a; padding:2px 8px; border-radius:20px; font-size:11px; font-weight:500; }
    .pill-red    { background:#fce8e8; color:#b83232; padding:2px 8px; border-radius:20px; font-size:11px; font-weight:500; }
    .pill-blue   { background:#e8f0fc; color:#1a4a8c; padding:2px 8px; border-radius:20px; font-size:11px; font-weight:500; }
    div[data-testid="stMetric"] label { font-size: 12px !important; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar Navigation ──
st.sidebar.markdown("## 📊 BizPro POS\n`v1.0 · Management Suite`")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate",
    ["🏠 Dashboard", "🧾 Point of Sale", "📦 Warehouse", "📑 Reports", "👤 Customers", "⭐ Loyalty"],
    label_visibility="collapsed",
)

st.sidebar.markdown("---")
st.sidebar.caption("Demo Prototype · Islamabad, PK")

# ── Route to pages ──
if page == "🏠 Dashboard":
    from pages_code import dashboard
    dashboard.show()
elif page == "🧾 Point of Sale":
    from pages_code import pos
    pos.show()
elif page == "📦 Warehouse":
    from pages_code import warehouse
    warehouse.show()
elif page == "📑 Reports":
    from pages_code import reports
    reports.show()
elif page == "👤 Customers":
    from pages_code import customers
    customers.show()
elif page == "⭐ Loyalty":
    from pages_code import loyalty
    loyalty.show()
