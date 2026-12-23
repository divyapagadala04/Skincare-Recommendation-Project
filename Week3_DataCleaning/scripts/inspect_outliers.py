
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

products = pd.read_csv(
    RAW_DIR / "product_info.csv",
    low_memory=False
)

# Inspect the 15 most expensive products
print("\nTOP 15 HIGHEST-PRICED PRODUCTS")
print("=" * 70)

print(
    products[
        ["product_name", "brand_name", "price_usd", "rating"]
    ]
    .sort_values("price_usd", ascending=False)
    .head(15)
    .to_string(index=False)
)

# Inspect products with the lowest ratings
print("\n15 PRODUCTS WITH LOWEST RATINGS")
print("=" * 70)

print(
    products[
        ["product_name", "brand_name", "price_usd", "rating"]
    ]
    .dropna(subset=["rating"])
    .sort_values("rating", ascending=True)
    .head(15)
    .to_string(index=False)
)

print("\nOutlier investigation completed.")
