
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

PROJECT_DIR = Path(__file__).resolve().parent.parent

WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PRODUCT_FILE = WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
REVIEW_FILE = WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"

OUTPUT_DIR = PROJECT_DIR / "visualizations"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# Load product data
products = pd.read_csv(PRODUCT_FILE)

# Load required review columns
reviews = pd.read_csv(
    REVIEW_FILE,
    usecols=["rating", "skin_type"],
    dtype={"rating": "Int64", "skin_type": "string"}
)

# Chart 1: Product price vs rating
price_rating = products.dropna(subset=["price_usd", "rating"])

plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=price_rating,
    x="price_usd",
    y="rating",
    alpha=0.5
)
plt.title("Relationship Between Product Price and Rating")
plt.xlabel("Product Price (USD)")
plt.ylabel("Product Rating")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "price_vs_rating.png", dpi=300)
plt.close()

# Chart 2: Product popularity vs rating
popularity_rating = products.dropna(subset=["loves_count", "rating"])

plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=popularity_rating,
    x="loves_count",
    y="rating",
    alpha=0.5
)
plt.title("Product Popularity vs Product Rating")
plt.xlabel("Loves Count")
plt.ylabel("Product Rating")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "popularity_vs_rating.png", dpi=300)
plt.close()

# Chart 3: Average customer rating by skin type
skin_rating = (
    reviews[reviews["skin_type"] != "unknown"]
    .groupby("skin_type", observed=True)["rating"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(9, 5))
sns.barplot(
    data=skin_rating,
    x="skin_type",
    y="rating"
)
plt.title("Average Customer Rating by Skin Type")
plt.xlabel("Skin Type")
plt.ylabel("Average Rating")
plt.ylim(0, 5)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "average_rating_by_skin_type.png", dpi=300)
plt.close()

print("\nBivariate EDA completed successfully!")
print("\nAverage rating by skin type:")
print(skin_rating)

print("\nGenerated files:")
for file in [
    "price_vs_rating.png",
    "popularity_vs_rating.png",
    "average_rating_by_skin_type.png"
]:
    print(file)
