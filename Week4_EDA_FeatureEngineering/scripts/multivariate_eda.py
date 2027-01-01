
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PRODUCT_FILE = WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
REVIEW_FILE = WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"

PROJECT_DIR = Path(
    r"C:\Yuva_Internship\Week4_EDA_FeatureEngineering"
)

VISUALIZATION_DIR = PROJECT_DIR / "visualizations"
OUTPUT_DIR = PROJECT_DIR / "outputs"

VISUALIZATION_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


# --------------------------------------------------
# 2. LOAD PRODUCT DATA
# --------------------------------------------------

print("\nLoading product dataset...")

products = pd.read_csv(PRODUCT_FILE)

numeric_columns = [
    "price_usd",
    "rating",
    "reviews",
    "loves_count",
    "child_count"
]

for column in numeric_columns:
    if column in products.columns:
        products[column] = pd.to_numeric(
            products[column],
            errors="coerce"
        )

products["primary_category"] = (
    products["primary_category"]
    .fillna("Unknown")
    .astype(str)
)

print("Product dataset loaded:", products.shape)


# --------------------------------------------------
# 3. LOAD REVIEW DATA IN CHUNKS
# --------------------------------------------------

print("\nLoading review dataset...")

review_parts = []

for chunk in pd.read_csv(
    REVIEW_FILE,
    usecols=["rating", "skin_type"],
    dtype={
        "rating": "float64",
        "skin_type": "string"
    },
    chunksize=100000
):
    review_parts.append(chunk)

reviews = pd.concat(
    review_parts,
    ignore_index=True
)

print("Review dataset loaded:", reviews.shape)


# --------------------------------------------------
# 4. CORRELATION HEATMAP
# --------------------------------------------------

print("\nCreating correlation heatmap...")

correlation_columns = [
    "price_usd",
    "rating",
    "reviews",
    "loves_count",
    "child_count"
]

correlation_data = products[
    correlation_columns
].dropna()

correlation_matrix = correlation_data.corr()

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)

plt.title("Correlation Heatmap of Product Features")
plt.tight_layout()

plt.savefig(
    VISUALIZATION_DIR / "correlation_heatmap.png",
    dpi=300
)

plt.close()

print("Correlation heatmap saved.")


# --------------------------------------------------
# 5. PRODUCT CATEGORY VS AVERAGE RATING
# --------------------------------------------------

print("\nAnalyzing product category and ratings...")

category_rating = (
    products.groupby("primary_category")["rating"]
    .agg(["mean", "count"])
    .dropna()
    .sort_values("mean", ascending=False)
)

category_rating.to_csv(
    OUTPUT_DIR / "category_average_rating.csv"
)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=category_rating.reset_index(),
    x="primary_category",
    y="mean"
)

plt.title("Average Product Rating by Category")
plt.xlabel("Product Category")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha="right")
plt.ylim(0, 5)
plt.tight_layout()

plt.savefig(
    VISUALIZATION_DIR / "category_average_rating.png",
    dpi=300
)

plt.close()

print("Category rating chart saved.")


# --------------------------------------------------
# 6. PRODUCT CATEGORY VS AVERAGE PRICE
# --------------------------------------------------

print("\nAnalyzing product category and price...")

category_price = (
    products.groupby("primary_category")["price_usd"]
    .agg(["mean", "median", "count"])
    .dropna()
    .sort_values("mean", ascending=False)
)

category_price.to_csv(
    OUTPUT_DIR / "category_price_summary.csv"
)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=category_price.reset_index(),
    x="primary_category",
    y="mean"
)

plt.title("Average Product Price by Category")
plt.xlabel("Product Category")
plt.ylabel("Average Price (USD)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    VISUALIZATION_DIR / "category_average_price.png",
    dpi=300
)

plt.close()

print("Category price chart saved.")


# --------------------------------------------------
# 7. SKIN TYPE VS CUSTOMER RATING
# --------------------------------------------------

print("\nAnalyzing skin type and customer ratings...")

skin_data = reviews[
    reviews["skin_type"].notna()
    & (reviews["skin_type"] != "unknown")
    & reviews["rating"].notna()
].copy()

# Sample records for a readable boxplot
skin_sample = skin_data.sample(
    n=min(30000, len(skin_data)),
    random_state=42
)

skin_order = (
    skin_sample.groupby("skin_type")["rating"]
    .median()
    .sort_values(ascending=False)
    .index
)

plt.figure(figsize=(11, 7))

sns.boxplot(
    data=skin_sample,
    x="skin_type",
    y="rating",
    order=skin_order
)

plt.title("Customer Rating Distribution by Skin Type")
plt.xlabel("Skin Type")
plt.ylabel("Customer Rating")
plt.ylim(0.5, 5.5)
plt.tight_layout()

plt.savefig(
    VISUALIZATION_DIR / "skin_type_rating_boxplot.png",
    dpi=300
)

plt.close()

# Save exact group-level statistics
skin_summary = (
    skin_data.groupby("skin_type")["rating"]
    .agg(["count", "mean", "median", "std"])
    .sort_values("mean", ascending=False)
)

skin_summary.to_csv(
    OUTPUT_DIR / "skin_type_rating_summary.csv"
)

print("Skin type rating chart saved.")


# --------------------------------------------------
# 8. PRODUCT POPULARITY VS PRICE BY CATEGORY
# --------------------------------------------------

print("\nAnalyzing product popularity and price...")

popularity_data = products[
    ["price_usd", "loves_count", "primary_category"]
].dropna().copy()

# Sample products to make the scatter plot readable
popularity_sample = popularity_data.sample(
    n=min(3000, len(popularity_data)),
    random_state=42
)

popularity_sample["log_loves_count"] = np.log1p(
    popularity_sample["loves_count"]
)

plt.figure(figsize=(12, 8))

sns.scatterplot(
    data=popularity_sample,
    x="log_loves_count",
    y="price_usd",
    hue="primary_category",
    alpha=0.65,
    s=35
)

plt.title("Product Popularity vs Price by Category")
plt.xlabel("Log(1 + Loves Count)")
plt.ylabel("Product Price (USD)")
plt.tight_layout()

plt.savefig(
    VISUALIZATION_DIR / "popularity_price_category.png",
    dpi=300
)

plt.close()

print("Popularity and price chart saved.")


# --------------------------------------------------
# 9. FINAL SUMMARY
# --------------------------------------------------

print("\n========== MULTIVARIATE EDA SUMMARY ==========")

print("\nCorrelation matrix:")
print(correlation_matrix.round(3))

print("\nAverage rating by category:")
print(category_rating.round(3))

print("\nAverage price by category:")
print(category_price.round(2))

print("\nSkin type rating summary:")
print(skin_summary.round(3))

print("\n========== COMPLETED ==========")

print("All multivariate EDA visualizations saved in:")
print(VISUALIZATION_DIR)

print("\nSummary CSV files saved in:")
print(OUTPUT_DIR)

print("\nMultivariate EDA completed successfully!")
