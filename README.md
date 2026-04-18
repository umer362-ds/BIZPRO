# BizPro POS — Streamlit App

Complete Business Management System built with Python + Streamlit.

## Pages Included
- Dashboard — KPIs, charts, transactions
- Point of Sale — Cart, checkout, receipt
- Warehouse — Stock list, low-stock alerts, add items
- Reports — Sales, Overall P&L, Stock report, CSV export
- Customers (CRM) — Search, level, points, WhatsApp
- Loyalty — Tiers, coupons, points calculator

---

## Setup in VS Code

### Step 1 — Open folder
Unzip / place the `bizpro` folder anywhere, then open it in VS Code:
```
File → Open Folder → select bizpro/
```

### Step 2 — Create virtual environment (recommended)
Open the VS Code terminal (Ctrl + `) and run:
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the app
```bash
streamlit run app.py
```

The browser will open automatically at **http://localhost:8501**

---

## File Structure
```
bizpro/
├── app.py               ← Main entry point (run this)
├── data.py              ← Shared sample data
├── requirements.txt     ← Dependencies
├── README.md
└── pages_code/
    ├── __init__.py
    ├── dashboard.py
    ├── pos.py
    ├── warehouse.py
    ├── reports.py
    ├── customers.py
    └── loyalty.py
```

---

## Next Steps — Connect a Real Database

Replace the sample data in `data.py` with real SQLite or PostgreSQL queries:

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect("bizpro.db")
products = pd.read_sql("SELECT * FROM products", conn)
customers = pd.read_sql("SELECT * FROM customers", conn)
```

For PostgreSQL use `psycopg2` or `SQLAlchemy`.
