
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"
VISUAL_DIR = BASE_DIR / "visualizations"

VISUAL_DIR.mkdir(parents=True, exist_ok=True)

print("Creating Week 3 visualizations...")

# ------------------------------------------------
# CHART 1: MISSING VALUES BEFORE AND AFTER
# ------------------------------------------------

comparison = pd.read_csv(
    OUTPUT_DIR / "before_after_quality_comparison.csv"
)

review_fields = [
    "skin_type",
    "skin_tone",
    "eye_color",
    "hair_color"
]

review_data = comparison[
    (comparison["dataset"] == "reviews") &
    (comparison["column"].isin(review_fields))
].copy()

plt.figure(figsize=(10, 6))

x = range(len(review_data))
width = 0.35

plt.bar(
    [i - width/2 for i in x],
    review_data["missing_before"],
    width,
    label="Before cleaning"
)

plt.bar(
    [i + width/2 for i in x],
    review_data["missing_after"],
    width,
    label="After cleaning"
)

plt.xticks(x, review_data["column"], rotation=15)
plt.ylabel("Number of missing values")
plt.title("Customer Profile Missing Values: Before vs After")
plt.legend()
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "missing_values_comparison.png",
    dpi=300
)
plt.close()

print("Chart 1 completed.")

# ------------------------------------------------
# CHART 2: PRODUCT PRICE DISTRIBUTION
# ------------------------------------------------

products = pd.read_csv(
    PROCESSED_DIR / "products_preprocessed.csv"
)

plt.figure(figsize=(10, 6))

plt.hist(
    products["price_usd"].dropna(),
    bins=50
)

plt.xlabel("Product price (USD)")
plt.ylabel("Number of products")
plt.title("Distribution of Beauty Product Prices")
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "product_price_distribution.png",
    dpi=300
)
plt.close()

print("Chart 2 completed.")

# ------------------------------------------------
# CHART 3: PRODUCT RATING DISTRIBUTION
# ------------------------------------------------

plt.figure(figsize=(10, 6))

plt.hist(
    products["rating"].dropna(),
    bins=20,
    edgecolor="black"
)

plt.xlabel("Product rating")
plt.ylabel("Number of products")
plt.title("Distribution of Product Ratings")
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "product_rating_distribution.png",
    dpi=300
)
plt.close()

print("Chart 3 completed.")

# ------------------------------------------------
# CHART 4: DATA QUALITY SUMMARY
# ------------------------------------------------

summary = pd.DataFrame({
    "Category": [
        "Products",
        "Reviews",
        "Profile fields treated",
        "Numeric conversion errors"
    ],
    "Count": [
        8494,
        1094411,
        4,
        0
    ]
})

plt.figure(figsize=(10, 6))

plt.bar(
    summary["Category"],
    summary["Count"]
)

plt.ylabel("Count")
plt.title("Week 3 Preprocessing Summary")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "preprocessing_summary.png",
    dpi=300
)
plt.close()

print("Chart 4 completed.")

print("\nAll four visualizations saved successfully!")
print("Location:", VISUAL_DIR)
