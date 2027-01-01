
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PRODUCT_FILE = WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
REVIEW_FILE = WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"

OUTPUT_DIR = PROJECT_DIR / "visualizations"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# Load product dataset
products = pd.read_csv(PRODUCT_FILE)

# Load only required review columns
reviews = pd.read_csv(
    REVIEW_FILE,
    usecols=["rating", "skin_type"],
    dtype={"rating": "Int64", "skin_type": "string"}
)

# Chart 1: Product price distribution
plt.figure(figsize=(9, 5))
sns.histplot(data=products, x="price_usd", bins=40, kde=True)
plt.title("Distribution of Skincare Product Prices")
plt.xlabel("Price (USD)")
plt.ylabel("Number of Products")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "product_price_distribution.png", dpi=300)
plt.close()

# Chart 2: Product category distribution
plt.figure(figsize=(10, 6))
category_counts = products["primary_category"].value_counts()
sns.barplot(x=category_counts.values, y=category_counts.index)
plt.title("Product Count by Category")
plt.xlabel("Number of Products")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "product_category_distribution.png", dpi=300)
plt.close()

# Chart 3: Customer rating distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=reviews, x="rating")
plt.title("Distribution of Customer Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "customer_rating_distribution.png", dpi=300)
plt.close()

print("\nThree EDA visualizations created successfully!")

for file in OUTPUT_DIR.glob("*.png"):
    print(file.name)
