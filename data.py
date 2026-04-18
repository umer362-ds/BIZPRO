# data.py  –  shared sample data for all pages

import pandas as pd

# ── Products / Inventory ──
products = pd.DataFrame([
    {"id":1,"sku":"BG-001","name":"Leather Tote Bag",    "brand":"LuxLeather","category":"Bags",        "buy":2800,"sale":4500,"qty":24,"reorder":5},
    {"id":2,"sku":"BG-002","name":"Canvas Backpack",      "brand":"UrbanEdge", "category":"Bags",        "buy":1200,"sale":2200,"qty":3, "reorder":5},
    {"id":3,"sku":"BG-003","name":"Mini Sling Bag",       "brand":"LuxLeather","category":"Bags",        "buy":900, "sale":1600,"qty":18,"reorder":4},
    {"id":4,"sku":"AC-001","name":"Silver Bracelet",      "brand":"GoldMark",  "category":"Accessories","buy":600, "sale":1200,"qty":42,"reorder":10},
    {"id":5,"sku":"AC-002","name":"Silk Scarf",           "brand":"SilkRoute", "category":"Accessories","buy":450, "sale":900, "qty":2, "reorder":8},
    {"id":6,"sku":"EL-001","name":"Bluetooth Speaker",    "brand":"SoundMax",  "category":"Electronics","buy":3200,"sale":5500,"qty":11,"reorder":3},
    {"id":7,"sku":"EL-002","name":"Phone Stand",          "brand":"TechGear",  "category":"Electronics","buy":280, "sale":550, "qty":35,"reorder":10},
    {"id":8,"sku":"CL-001","name":"Linen Kurta",          "brand":"DesiWear",  "category":"Clothing",   "buy":1800,"sale":3200,"qty":0, "reorder":6},
    {"id":9,"sku":"BG-004","name":"Travel Duffel",        "brand":"UrbanEdge", "category":"Bags",        "buy":3500,"sale":5800,"qty":7, "reorder":4},
    {"id":10,"sku":"AC-003","name":"Leather Belt",        "brand":"LuxLeather","category":"Accessories","buy":700, "sale":1400,"qty":28,"reorder":8},
    {"id":11,"sku":"EL-003","name":"USB-C Hub",           "brand":"TechGear",  "category":"Electronics","buy":1800,"sale":3200,"qty":15,"reorder":5},
    {"id":12,"sku":"CL-002","name":"Cotton Shawl",        "brand":"DesiWear",  "category":"Clothing",   "buy":900, "sale":1600,"qty":22,"reorder":6},
])

# ── Customers ──
customers = pd.DataFrame([
    {"id":"C001","name":"Ayesha Malik", "phone":"0312-3456789","city":"Islamabad", "first_purchase":"2024-02-10","total_spend":68000,"points":1800,"coupon":"ELITE25"},
    {"id":"C002","name":"Hassan Raza",  "phone":"0333-9876543","city":"Rawalpindi","first_purchase":"2024-06-15","total_spend":42500,"points":1200,"coupon":"GOLD15"},
    {"id":"C003","name":"Sana Iqbal",   "phone":"0345-6543210","city":"Lahore",    "first_purchase":"2025-01-20","total_spend":21000,"points":650, "coupon":"LOYALTY10"},
    {"id":"C004","name":"Bilal Khan",   "phone":"0311-2223344","city":"Islamabad", "first_purchase":"2025-03-05","total_spend":13000,"points":380, "coupon":""},
    {"id":"C005","name":"Fatima Zaidi", "phone":"0321-4455667","city":"Karachi",   "first_purchase":"2025-08-10","total_spend":8500, "points":220, "coupon":"LOYALTY10"},
    {"id":"C006","name":"Usman Ali",    "phone":"0300-1122334","city":"Islamabad", "first_purchase":"2025-11-28","total_spend":5200, "points":90,  "coupon":""},
    {"id":"C007","name":"Nadia Shah",   "phone":"0302-5566778","city":"Faisalabad","first_purchase":"2026-01-14","total_spend":3200, "points":40,  "coupon":""},
    {"id":"C008","name":"Zain Ahmed",   "phone":"0315-8899001","city":"Islamabad", "first_purchase":"2026-03-02","total_spend":1800, "points":18,  "coupon":""},
])

# ── Recent Transactions ──
transactions = pd.DataFrame([
    {"invoice":"INV-1042","customer":"Ayesha Malik","items":3,"amount":7200, "method":"Cash",  "status":"Paid"},
    {"invoice":"INV-1041","customer":"Hassan Raza", "items":1,"amount":4500, "method":"Bank",  "status":"Paid"},
    {"invoice":"INV-1040","customer":"Walk-in",     "items":2,"amount":2750, "method":"Cash",  "status":"Paid"},
    {"invoice":"INV-1039","customer":"Sana Iqbal",  "items":4,"amount":9800, "method":"Bank",  "status":"Pending"},
    {"invoice":"INV-1038","customer":"Bilal Khan",  "items":1,"amount":1600, "method":"Cash",  "status":"Paid"},
])

# ── Sales Report data ──
sales_report = pd.DataFrame([
    {"invoice":"INV-1042","date":"18 Apr","customer":"Ayesha Malik","product":"Leather Tote Bag",   "sale":4500,"profit":1700,"margin":37.8},
    {"invoice":"INV-1041","date":"18 Apr","customer":"Hassan Raza", "product":"Travel Duffel",       "sale":5800,"profit":2300,"margin":39.7},
    {"invoice":"INV-1040","date":"17 Apr","customer":"Walk-in",     "product":"Silver Bracelet",     "sale":1200,"profit":600, "margin":50.0},
    {"invoice":"INV-1039","date":"17 Apr","customer":"Sana Iqbal",  "product":"Canvas Backpack",     "sale":2200,"profit":1000,"margin":45.5},
    {"invoice":"INV-1038","date":"16 Apr","customer":"Bilal Khan",  "product":"Mini Sling Bag",      "sale":1600,"profit":700, "margin":43.8},
    {"invoice":"INV-1037","date":"16 Apr","customer":"Fatima Zaidi","product":"Bluetooth Speaker",   "sale":5500,"profit":2300,"margin":41.8},
    {"invoice":"INV-1036","date":"15 Apr","customer":"Usman Ali",   "product":"Phone Stand",         "sale":550, "profit":270, "margin":49.1},
])

# ── Loyalty levels ──
loyalty_levels = [
    {"level":"L1","tier":"Bronze",   "min_spend":5000,   "pts_per_1000":10,"customers":48},
    {"level":"L2","tier":"Silver",   "min_spend":10000,  "pts_per_1000":12,"customers":36},
    {"level":"L3","tier":"Gold",     "min_spend":20000,  "pts_per_1000":15,"customers":28},
    {"level":"L4","tier":"Platinum", "min_spend":40000,  "pts_per_1000":18,"customers":18},
    {"level":"L5","tier":"Diamond",  "min_spend":65000,  "pts_per_1000":22,"customers":12},
    {"level":"L6","tier":"Elite",    "min_spend":100000, "pts_per_1000":30,"customers":6},
]

coupons = [
    {"code":"LOYALTY10","discount":"10%","min_spend":5000, "min_level":"L2","used":34},
    {"code":"GOLD15",   "discount":"15%","min_spend":20000,"min_level":"L3","used":12},
    {"code":"ELITE25",  "discount":"25%","min_spend":65000,"min_level":"L5","used":4},
]

def get_level(spend: int) -> dict:
    if spend >= 100000: return {"label":"L6","tier":"Elite"}
    if spend >= 65000:  return {"label":"L5","tier":"Diamond"}
    if spend >= 40000:  return {"label":"L4","tier":"Platinum"}
    if spend >= 20000:  return {"label":"L3","tier":"Gold"}
    if spend >= 10000:  return {"label":"L2","tier":"Silver"}
    if spend >= 5000:   return {"label":"L1","tier":"Bronze"}
    return {"label":"—","tier":"New"}

def fmt(amount: int) -> str:
    return f"₨{amount:,}"
