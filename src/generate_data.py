import numpy as np
import pandas as pd
from datetime import datetime

np.random.seed(42)

# ---------- 1. Products ----------
products = [
    ("P001", "Milk 1L", "Dairy", 7, 0.65, 1.19, "SUP_01", 2),
    ("P002", "Butter 250g", "Dairy", 30, 1.20, 2.49, "SUP_01", 2),
    ("P003", "Yogurt 500g", "Dairy", 10, 0.55, 1.29, "SUP_01", 2),
    ("P004", "Cheese 200g", "Dairy", 20, 1.50, 3.29, "SUP_02", 3),
    ("P005", "Cream 200ml", "Dairy", 10, 0.50, 1.49, "SUP_02", 2),
    ("P006", "Bread 500g", "Bakery", 4, 0.70, 1.79, "SUP_03", 1),
    ("P007", "Croissant", "Bakery", 3, 0.35, 0.99, "SUP_03", 1),
    ("P008", "Bread Roll", "Bakery", 3, 0.20, 0.59, "SUP_03", 1),
    ("P009", "Pretzel", "Bakery", 3, 0.30, 0.89, "SUP_04", 1),
    ("P010", "Muffin", "Bakery", 5, 0.45, 1.29, "SUP_04", 2),
    ("P011", "Mineral Water 1.5L", "Beverages", 365, 0.30, 0.79, "SUP_05", 2),
    ("P012", "Orange Juice 1L", "Beverages", 14, 0.90, 2.19, "SUP_05", 3),
    ("P013", "Cola 1.5L", "Beverages", 180, 0.55, 1.49, "SUP_06", 3),
    ("P014", "Beer 0.5L", "Beverages", 270, 0.50, 1.29, "SUP_06", 2),
    ("P015", "Energy Drink 250ml", "Beverages", 365, 0.60, 1.79, "SUP_06", 3),
    ("P016", "Apples 1kg", "Produce", 14, 1.10, 2.49, "SUP_07", 1),
    ("P017", "Bananas 1kg", "Produce", 7, 0.90, 1.99, "SUP_07", 1),
    ("P018", "Tomatoes 500g", "Produce", 5, 0.80, 1.79, "SUP_07", 1),
    ("P019", "Potatoes 2kg", "Produce", 30, 0.90, 1.99, "SUP_08", 2),
    ("P020", "Onions 1kg", "Produce", 20, 0.60, 1.39, "SUP_08", 2),
    ("P021", "Frozen Pizza", "Frozen", 180, 1.40, 3.49, "SUP_09", 3),
    ("P022", "Frozen Vegetables 500g", "Frozen", 270, 1.00, 2.49, "SUP_09", 3),
    ("P023", "Ice Cream 1L", "Frozen", 180, 1.80, 3.99, "SUP_10", 4),
    ("P024", "Ready Meal 400g", "Frozen", 120, 1.60, 3.79, "SUP_10", 4),
]

products_df = pd.DataFrame(products, columns=[
    "product_id", "product_name", "category", "shelf_life_days",
    "unit_cost", "unit_price", "supplier_id", "lead_time_days"
])

# ---------- 2. Stores ----------
stores = [
    ("STORE_01", "Vienna", "large", "East"),
    ("STORE_02", "Vienna", "medium", "East"),
    ("STORE_03", "Graz", "medium", "South"),
    ("STORE_04", "Linz", "medium", "North"),
    ("STORE_05", "Salzburg", "medium", "West"),
    ("STORE_06", "Innsbruck", "small", "West"),
    ("STORE_07", "Klagenfurt", "small", "South"),
    ("STORE_08", "Villach", "small", "South"),
    ("STORE_09", "Wels", "small", "North"),
    ("STORE_10", "St. Poelten", "small", "East"),
]
stores_df = pd.DataFrame(stores, columns=["store_id", "city", "store_size", "region"])

# ---------- 3. Weather ----------
dates = pd.date_range(datetime(2022, 1, 1), datetime(2024, 12, 31), freq="D")
weather = []
for d in dates:
    day_of_year = d.timetuple().tm_yday
    seasonal = 12 + 12 * np.sin(2 * np.pi * (day_of_year - 100) / 365)
    temp = seasonal + np.random.normal(0, 3)
    rain = max(0, np.random.normal(1.5, 3)) if np.random.random() < 0.35 else 0
    weather.append({"date": d, "temperature_c": round(temp, 1), "rain_mm": round(rain, 1)})
weather_df = pd.DataFrame(weather)

# ---------- 4. Austrian holidays ----------
austrian_holidays = set()
for year in [2022, 2023, 2024]:
    austrian_holidays.update([
        datetime(year, 1, 1), datetime(year, 1, 6), datetime(year, 5, 1),
        datetime(year, 8, 15), datetime(year, 10, 26), datetime(year, 11, 1),
        datetime(year, 12, 8), datetime(year, 12, 25), datetime(year, 12, 26),
    ])

def is_holiday(d):
    return int(d in austrian_holidays or d.weekday() == 6)

# ---------- 5. Sales + Payments ----------
all_sales = []
all_payments = []
payment_methods = ["Cash", "Card", "Mobile"]

base_demand_map = {
    "Dairy": 40, "Bakery": 55, "Beverages": 70,
    "Produce": 45, "Frozen": 30
}

weather_lookup = weather_df.set_index("date")

for store in stores_df.itertuples():
    store_size_factor = {"small": 0.6, "medium": 1.0, "large": 1.4}[store.store_size]
    for product in products_df.itertuples():
        base_demand = base_demand_map[product.category]
        for d in dates:
            w = weather_lookup.loc[d]
            weekday = d.weekday()
            is_hol = is_holiday(d)
            is_promo = 1 if np.random.random() < 0.05 else 0

            if product.category == "Beverages":
                temp_effect = 1 + max(0, (w["temperature_c"] - 20) * 0.04)
            elif product.category == "Frozen":
                temp_effect = 1 + max(0, (w["temperature_c"] - 22) * 0.05)
            elif product.category == "Dairy":
                temp_effect = 1 + max(0, (w["temperature_c"] - 25) * 0.01)
            else:
                temp_effect = 1.0

            if is_hol:
                weekday_factor = 0
            elif weekday == 4:
                weekday_factor = 1.25
            elif weekday == 5:
                weekday_factor = 1.35
            else:
                weekday_factor = 1.0

            promo_factor = 2.5 if is_promo else 1.0
            noise = max(0.1, np.random.normal(1.0, 0.15))

            units = int(base_demand * store_size_factor * temp_effect *
                        weekday_factor * promo_factor * noise)
            units = max(0, units)

            price = round(product.unit_price * (0.8 if is_promo else 1.0), 2)

            all_sales.append({
                "date": d, "store_id": store.store_id, "product_id": product.product_id,
                "units_sold": units, "price": price, "promotion": is_promo,
                "holiday": is_hol, "temperature_c": w["temperature_c"],
                "rain_mm": w["rain_mm"], "weekday": d.strftime("%A"),
                "month": d.month, "category": product.category,
            })

            if units > 0:
                weights = np.array([0.35, 0.50, 0.15])
                if weekday in [4, 5]:
                    weights = np.array([0.25, 0.55, 0.20])
                if is_promo:
                    weights = np.array([0.30, 0.50, 0.20])
                weights = weights / weights.sum()
                split = np.random.multinomial(units, weights)
                failed_rate = 0.02 if weekday not in [4, 5] else 0.05

                for method, count in zip(payment_methods, split):
                    if count == 0:
                        continue
                    failed = np.random.binomial(count, failed_rate)
                    all_payments.append({
                        "date": d, "store_id": store.store_id,
                        "product_id": product.product_id,
                        "payment_method": method,
                        "units_sold": int(count),
                        "avg_transaction_value": round(price * (1 + np.random.normal(0, 0.1)), 2),
                        "failed_transactions": int(failed),
                    })

sales_df = pd.DataFrame(all_sales)
payments_df = pd.DataFrame(all_payments)

print("Products:", products_df.shape)
print("Stores:", stores_df.shape)
print("Weather:", weather_df.shape)
print("Sales:", sales_df.shape)
print("Payments:", payments_df.shape)

products_df.to_csv("data/raw/products.csv", index=False)
stores_df.to_csv("data/raw/stores.csv", index=False)
weather_df.to_csv("data/raw/weather.csv", index=False)
sales_df.to_csv("data/raw/sales.csv", index=False)
payments_df.to_csv("data/raw/payments.csv", index=False)
print("Saved all CSVs to data/raw/")