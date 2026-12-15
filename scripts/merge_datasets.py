
import pandas as pd

# Load both datasets
reviews = pd.read_csv(
    "data/reviews_combined.csv",
    low_memory=False,
    dtype={"author_id": "string"}
)

products = pd.read_csv(
    "data/product_info.csv",
    low_memory=False
)

print("Both datasets loaded successfully!")

# Check unique product IDs
print("\n--- PRODUCT ID ANALYSIS ---")
print("Unique review product IDs:",
      reviews["product_id"].nunique())

print("Unique catalog product IDs:",
      products["product_id"].nunique())

# Merge datasets using product_id
merged = reviews.merge(
    products,
    on="product_id",
    how="left",
    suffixes=("_review", "_catalog"),
    indicator=True,
    validate="many_to_one"
)

# Check matching records
print("\n--- MERGE RESULTS ---")
print(merged["_merge"].value_counts())

# Keep matched records
merged = merged[merged["_merge"] == "both"].copy()

# Keep skincare products
skincare = merged[
    merged["primary_category"].str.lower() == "skincare"
].copy()

print("\n--- SKINCARE DATASET ---")
print("Total skincare review records:", len(skincare))
print("Unique skincare products:",
      skincare["product_id"].nunique())

# Save the merged dataset
skincare.drop(columns=["_merge"]).to_csv(
    "data/merged_skincare_reviews.csv",
    index=False
)

print("\nMerged skincare dataset saved successfully!")
