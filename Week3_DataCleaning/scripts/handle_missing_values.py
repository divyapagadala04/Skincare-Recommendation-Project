
import pandas as pd
from pathlib import Path

# Set project directories
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load product information
products = pd.read_csv(
    RAW_DIR / "product_info.csv",
    low_memory=False
)

# Load reviews
reviews = pd.read_csv(
    RAW_DIR / "reviews_combined.csv",
    low_memory=False,
    dtype={"author_id": "string"}
)

print("Original datasets loaded successfully.")

# -----------------------------------------
# 1. Handle missing customer profile fields
# -----------------------------------------

profile_columns = [
    "skin_type",
    "skin_tone",
    "eye_color",
    "hair_color"
]

for column in profile_columns:
    reviews[column] = reviews[column].fillna("Unknown")


# -----------------------------------------
# 2. Add missing-value indicators
# -----------------------------------------

products["ingredients_missing"] = (
    products["ingredients"].isna().astype(int)
)

reviews["helpfulness_missing"] = (
    reviews["helpfulness"].isna().astype(int)
)

reviews["recommendation_missing"] = (
    reviews["is_recommended"].isna().astype(int)
)


# -----------------------------------------
# 3. Save cleaned datasets
# -----------------------------------------

products.to_csv(
    PROCESSED_DIR / "products_missing_handled.csv",
    index=False
)

reviews.to_csv(
    PROCESSED_DIR / "reviews_missing_handled.csv",
    index=False
)


# -----------------------------------------
# 4. Generate missing-value comparison
# -----------------------------------------

comparison = []

for dataset_name, original_file, cleaned_df in [
    ("Products", RAW_DIR / "product_info.csv", products),
    ("Reviews", RAW_DIR / "reviews_combined.csv", reviews)
]:

    original = pd.read_csv(
        original_file,
        nrows=0
    )

    original_columns = original.columns.tolist()

    for column in original_columns:
        before = pd.read_csv(
            original_file,
            usecols=[column],
            low_memory=False
        )[column].isna().sum()

        after = cleaned_df[column].isna().sum()

        comparison.append({
            "dataset": dataset_name,
            "column": column,
            "missing_before": before,
            "missing_after": after
        })

comparison_df = pd.DataFrame(comparison)

comparison_df.to_csv(
    OUTPUT_DIR / "missing_values_comparison.csv",
    index=False
)

print("\nMissing-value treatment completed.")
print("Processed datasets saved successfully.")
print("Comparison report saved successfully.")

print("\nReview profile missing values after treatment:")
print(reviews[profile_columns].isnull().sum())
