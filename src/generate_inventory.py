import numpy as np
import pandas as pd

np.random.seed(42)

sales = pd.read_csv("data/raw/sales.csv")
products = pd.read_csv("data/raw/products.csv")
sales["date"] = pd.to_datetime(sales["date"])

# ساخت جدول موجودی برای هر (store, product, date)
inventory_rows = []

# مرتب‌سازی بر اساس store و product و date
sales_sorted = sales.sort_values(["store_id", "product_id", "date"]).reset_index(drop=True)

for (store_id, product_id), group in sales_sorted.groupby(["store_id", "product_id"]):
    product = products[products["product_id"] == product_id].iloc[0]
    shelf_life = int(product["shelf_life_days"])
    lead_time = int(product["lead_time_days"])

    # نقطه شروع موجودی
    stock = np.random.randint(50, 150)

    for _, row in group.iterrows():
        demand = int(row["units_sold"])

        # اگر روز تعطیل (یکشنبه یا تعطیلات رسمی) بود، فروش صفر و موجودی تغییر نمی‌کند
        if row["holiday"] == 1:
            inventory_rows.append({
                "date": row["date"], "store_id": store_id, "product_id": product_id,
                "stock_on_hand": stock,
                "reorder_point": int(demand * (lead_time + 1)),
                "stockout": 0,
                "waste_units": 0,
            })
            continue

        # اگر موجودی کافی نبود → Stockout
        if stock < demand:
            stockout_units = demand - stock
            sold = stock
            stock = 0
            stockout = 1
        else:
            sold = demand
            stock -= demand
            stockout = 0

        # Waste: اگر موجودی زیاد ماند و shelf_life کوتاه بود
        waste = 0
        if shelf_life <= 7 and stock > demand * 2:
            waste = int(stock * np.random.uniform(0.05, 0.15))
            stock -= waste

        # سفارش مجدد (reorder) اگر زیر reorder_point برود
        reorder_point = int(demand * (lead_time + 1))
        if stock < reorder_point:
            order_qty = int(demand * lead_time * np.random.uniform(1.0, 1.5))
            stock += order_qty

        inventory_rows.append({
            "date": row["date"], "store_id": store_id, "product_id": product_id,
            "stock_on_hand": stock,
            "reorder_point": reorder_point,
            "stockout": stockout,
            "waste_units": waste,
        })

inventory_df = pd.DataFrame(inventory_rows)
print("Inventory:", inventory_df.shape)
inventory_df.to_csv("data/raw/inventory.csv", index=False)
print("Saved: data/raw/inventory.csv")