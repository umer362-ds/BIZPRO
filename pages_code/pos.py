# pages_code/pos.py

import streamlit as st
import random, datetime
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import data as D


def show():
    st.title("🧾 Point of Sale")
    st.caption("Quick sale terminal · Cash Register #1")

    # ── Session state for cart ──
    if "cart" not in st.session_state:
        st.session_state.cart = {}   # {product_id: qty}
    if "last_receipt" not in st.session_state:
        st.session_state.last_receipt = None

    left, right = st.columns([2, 1])

    # ─── LEFT: Product Grid ───
    with left:
        search = st.text_input("🔍 Search product or scan barcode", placeholder="e.g. Bag, BG-001…")
        cats = ["All"] + sorted(D.products["category"].unique().tolist())
        cat = st.selectbox("Category", cats, label_visibility="collapsed")

        filtered = D.products.copy()
        if cat != "All":
            filtered = filtered[filtered["category"] == cat]
        if search:
            mask = (
                filtered["name"].str.lower().str.contains(search.lower()) |
                filtered["sku"].str.lower().str.contains(search.lower())
            )
            filtered = filtered[mask]
        filtered = filtered[filtered["qty"] > 0]

        st.markdown("---")
        # Show products in 3-column grid
        cols = st.columns(3)
        for idx, (_, row) in enumerate(filtered.iterrows()):
            with cols[idx % 3]:
                in_cart = st.session_state.cart.get(row["id"], 0)
                label = f"**{row['name']}**\n\n₨{row['sale']:,}\n\nStock: {row['qty']} | {row['category']}"
                btn_label = f"{'✅ ' if in_cart else ''}Add  +{' ('+str(in_cart)+')' if in_cart else ''}"
                if st.button(btn_label, key=f"prod_{row['id']}", use_container_width=True, help=row["sku"]):
                    st.session_state.cart[row["id"]] = in_cart + 1
                    st.rerun()
                st.caption(f"₨{row['sale']:,} · {row['sku']}")

    # ─── RIGHT: Cart ───
    with right:
        st.subheader("🛒 Cart")
        cart = st.session_state.cart
        ids = [k for k, v in cart.items() if v > 0]

        if not ids:
            st.info("Select items from the left to add to cart.")
        else:
            subtotal = 0
            for pid in ids:
                row = D.products[D.products["id"] == pid].iloc[0]
                line_total = row["sale"] * cart[pid]
                subtotal += line_total
                c1, c2, c3 = st.columns([3, 2, 2])
                c1.write(f"**{row['name']}**")
                new_qty = c2.number_input("", min_value=0, max_value=int(row["qty"]),
                                          value=int(cart[pid]), key=f"qty_{pid}",
                                          label_visibility="collapsed")
                if new_qty != cart[pid]:
                    if new_qty == 0:
                        del st.session_state.cart[pid]
                    else:
                        st.session_state.cart[pid] = new_qty
                    st.rerun()
                c3.write(f"₨{line_total:,}")

            st.divider()
            st.markdown(f"**Subtotal:** ₨{subtotal:,}")
            st.markdown(f"**Discount:** ₨0")
            st.markdown(f"**Tax:** ₨0")
            st.markdown(f"### Total: ₨{subtotal:,}")

            c_cash, c_bank = st.columns(2)
            if c_cash.button("💵 Cash", use_container_width=True, type="primary"):
                _checkout("Cash", subtotal)
            if c_bank.button("🏦 Bank", use_container_width=True):
                _checkout("Bank Transfer", subtotal)

            if st.button("🗑️ Clear Cart", use_container_width=True):
                st.session_state.cart = {}
                st.session_state.last_receipt = None
                st.rerun()

        # ── Receipt ──
        if st.session_state.last_receipt:
            r = st.session_state.last_receipt
            st.divider()
            st.markdown("#### 🧾 Receipt")
            st.code(
                f"{'BizPro POS':^32}\n"
                f"{'Islamabad':^32}\n"
                f"{r['time']:^32}\n"
                f"{'─'*32}\n"
                f"Invoice : {r['invoice']}\n"
                f"Payment : {r['method']}\n"
                f"{'─'*32}\n" +
                "".join(f"{l['name'][:18]:<18} x{l['qty']} ₨{l['total']:>6,}\n" for l in r["lines"]) +
                f"{'─'*32}\n"
                f"{'TOTAL':<18}    ₨{r['total']:>6,}\n"
                f"{'─'*32}\n"
                f"{'Thank you!':^32}",
                language=None,
            )


def _checkout(method: str, total: int):
    cart = st.session_state.cart
    lines = []
    for pid, qty in cart.items():
        row = D.products[D.products["id"] == pid].iloc[0]
        lines.append({"name": row["name"], "qty": qty, "total": row["sale"] * qty})

    st.session_state.last_receipt = {
        "invoice": f"INV-{random.randint(1000,9999)}",
        "time": datetime.datetime.now().strftime("%d %b %Y  %H:%M"),
        "method": method,
        "lines": lines,
        "total": total,
    }
    st.session_state.cart = {}
    st.success(f"✅ Payment received via {method}! Receipt generated.")
    st.rerun()
