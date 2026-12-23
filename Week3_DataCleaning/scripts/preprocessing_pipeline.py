
from pathlib import Path
import pandas as pd
import numpy as np

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PRODUCT_FILE = RAW_DIR / "product_info.csv"
REVIEW_FILE = RAW_DIR / "reviews_combined.csv"

# --------------------------------------------------
# 2. PRODUCT DATA PREPROCESSING
# --------------------------------------------------

print("\nStarting product preprocessing...")

products = pd.read_csv(
    PRODUCT_FILE,
    dtype={"product_id": "string"}
)

original_product_count = len(products)

# Record missing ingredients before treatment
products["ingredients_missing"] = (
    products["ingredients"].isna().astype(int)
)

# Standardize text columns
text_columns = products.select_dtypes(
    include=["object", "string"]
).columns

for column in text_columns:
    products[column] = products[column].str.strip()

# Standardize category labels
category_columns = [
    "primary_category",
    "secondary_category",
    "tertiary_category"
]

for column in category_columns:
    if column in products.columns:
        products[column] = products[column].str.lower()

# Convert numeric columns safely
numeric_columns = [
    "loves_count",
    "rating",
    "reviews",
    "price_usd",
    "value_price_usd",
    "sale_price_usd",
    "child_count",
    "child_max_price",
    "child_min_price"
]

conversion_errors = []

for column in numeric_columns:
    if column in products.columns:
        original_values = products[column].copy()
        converted = pd.to_numeric(
            original_values, errors="coerce"
        )

        errors = (
            original_values.notna() & converted.isna()
        ).sum()

        conversion_errors.append({
            "dataset": "products",
            "column": column,
            "conversion_errors": int(errors)
        })

        products[column] = converted

# Min-Max normalization
normalization_columns = [
    "price_usd",
    "loves_count",
    "reviews",
    "rating"
]

for column in normalization_columns:
    if column in products.columns:
        minimum = products[column].min()
        maximum = products[column].max()

        if pd.notna(minimum) and pd.notna(maximum):
            if maximum != minimum:
                products[column + "_normalized"] = (
                    (products[column] - minimum)
                    / (maximum - minimum)
                )
            else:
                products[column + "_normalized"] = 0.0

products.to_csv(
    PROCESSED_DIR / "products_preprocessed.csv",
    index=False
)

print("Product preprocessing completed.")
print("Product records:", len(products))

# --------------------------------------------------
# 3. REVIEW DATA PREPROCESSING
# --------------------------------------------------

print("\nStarting review preprocessing...")

chunk_size = 100000
total_reviews = 0
review_conversion_errors = []
missing_summary = []

first_chunk = True

review_text_columns = [
    "review_text",
    "review_title",
    "skin_tone",
    "eye_color",
    "skin_type",
    "hair_color",
    "product_name",
    "brand_name"
]

profile_columns = [
    "skin_type",
    "skin_tone",
    "eye_color",
    "hair_color"
]

review_numeric_columns = [
    "rating",
    "helpfulness",
    "total_feedback_count",
    "total_neg_feedback_count",
    "total_pos_feedback_count",
    "price_usd"
]

for chunk in pd.read_csv(
    REVIEW_FILE,
    chunksize=chunk_size,
    dtype={
        "author_id": "string",
        "product_id": "string"
    }
):

    # Remove unnecessary exported index column
    if "Unnamed: 0" in chunk.columns:
        chunk.drop(columns=["Unnamed: 0"], inplace=True)

    # Add missingness indicators before treatment
    if "helpfulness" in chunk.columns:
        chunk["helpfulness_missing"] = (
            chunk["helpfulness"].isna().astype(int)
        )

    if "is_recommended" in chunk.columns:
        chunk["recommendation_missing"] = (
            chunk["is_recommended"].isna().astype(int)
        )

    # Clean text fields
    for column in review_text_columns:
        if column in chunk.columns:
            chunk[column] = chunk[column].str.strip()

    # Standardize profile categories
    for column in profile_columns:
        if column in chunk.columns:
            chunk[column] = (
                chunk[column].str.lower().fillna("unknown")
            )

    # Convert review dates
    if "submission_time" in chunk.columns:
        chunk["submission_time"] = pd.to_datetime(
            chunk["submission_time"],
            errors="coerce"
        )

    # Convert numeric fields
    for column in review_numeric_columns:
        if column in chunk.columns:
            original_values = chunk[column].copy()

            converted = pd.to_numeric(
                original_values, errors="coerce"
            )

            errors = (
                original_values.notna() & converted.isna()
            ).sum()

            review_conversion_errors.append({
                "column": column,
                "conversion_errors": int(errors)
            })

            chunk[column] = converted

    # Record remaining missing values
    if first_chunk:
        for column in chunk.columns:
            missing_summary.append({
                "column": column,
                "missing_after_treatment": int(
                    chunk[column].isna().sum()
                )
            })

    # Append processed chunks to one CSV
    output_file = PROCESSED_DIR / "reviews_preprocessed.csv"

    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    total_reviews += len(chunk)
    first_chunk = False

    print("Processed review records:", total_reviews)

print("\nReview preprocessing completed.")

# --------------------------------------------------
# 4. VALIDATION
# --------------------------------------------------

validation = pd.DataFrame([
    {
        "dataset": "products",
        "original_records": original_product_count,
        "processed_records": len(products),
        "record_count_preserved": (
            original_product_count == len(products)
        )
    },
    {
        "dataset": "reviews",
        "original_records": 1094411,
        "processed_records": total_reviews,
        "record_count_preserved": (
            total_reviews == 1094411
        )
    }
])

validation.to_csv(
    OUTPUT_DIR / "pipeline_validation.csv",
    index=False
)

# Save conversion error report
all_errors = pd.DataFrame(conversion_errors)

if review_conversion_errors:
    review_errors = (
        pd.DataFrame(review_conversion_errors)
        .groupby("column", as_index=False)
        ["conversion_errors"].sum()
    )
    review_errors["dataset"] = "reviews"
    all_errors = pd.concat(
        [all_errors, review_errors],
        ignore_index=True
    )

all_errors.to_csv(
    OUTPUT_DIR / "pipeline_conversion_errors.csv",
    index=False
)

print("\n================================")
print("PREPROCESSING PIPELINE COMPLETED")
print("================================")
print(validation.to_string(index=False))
print("\nOutput files saved in data/processed/")
print("Validation reports saved in outputs/")
