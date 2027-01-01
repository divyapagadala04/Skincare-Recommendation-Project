
from pathlib import Path
import pandas as pd

WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PRODUCT_FILE = WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
REVIEW_FILE = WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"

print("\n========== PRODUCT DATASET PROFILE ==========")

products = pd.read_csv(PRODUCT_FILE)

print("Dataset shape:", products.shape)

print("\nMissing values:")
print(products.isnull().sum().sort_values(ascending=False))

print("\nNumerical statistics:")
print(products[["price_usd", "rating", "reviews", "loves_count"]].describe())

print("\nTop 10 product categories:")
print(products["primary_category"].value_counts().head(10))


print("\n========== REVIEW DATASET PROFILE ==========")

total_rows = 0
missing_values = {}
rating_counts = {}
skin_type_counts = {}
recommendation_counts = {}

for chunk in pd.read_csv(
    REVIEW_FILE,
    chunksize=100000,
    dtype={"author_id": "string"}
):

    total_rows += len(chunk)

    for column, count in chunk.isnull().sum().items():
        missing_values[column] = missing_values.get(column, 0) + count

    for value, count in chunk["rating"].value_counts().items():
        rating_counts[value] = rating_counts.get(value, 0) + count

    for value, count in chunk["skin_type"].value_counts().items():
        skin_type_counts[value] = skin_type_counts.get(value, 0) + count

    for value, count in chunk["is_recommended"].value_counts().items():
        recommendation_counts[value] = (
            recommendation_counts.get(value, 0) + count
        )

print("\nTotal review records:", total_rows)

print("\nMissing values:")
print(pd.Series(missing_values).sort_values(ascending=False))

print("\nRating distribution:")
print(pd.Series(rating_counts).sort_index())

print("\nSkin type distribution:")
print(pd.Series(skin_type_counts).sort_values(ascending=False))

print("\nRecommendation distribution:")
print(pd.Series(recommendation_counts).sort_index())

print("\nFull dataset profiling completed successfully!")
