import pandas as pd
import os

os.makedirs("data/sample", exist_ok=True)

# فایل‌های اصلی که می‌خواهیم نمونه‌شان را داشته باشیم
files_to_sample = [
    ("data/raw/products.csv", 100),
    ("data/raw/stores.csv", 100),
    ("data/raw/weather.csv", 365),
    ("data/raw/sales.csv", 2000),
    ("data/raw/payments.csv", 2000),
    ("data/raw/inventory.csv", 2000),
    ("data/processed/test_predictions.csv", 2000),
    ("data/processed/train.csv", 2000),
    ("data/processed/val.csv", 2000),
    ("data/processed/test.csv", 2000),
]

for path, n in files_to_sample:
    if os.path.exists(path):
        df = pd.read_csv(path)
        sample = df.head(n)
        name = os.path.basename(path)
        sample.to_csv(f"data/sample/{name}", index=False)
        print(f"Saved {name}: {sample.shape}")
    else:
        print(f"Skipped (not found): {path}")