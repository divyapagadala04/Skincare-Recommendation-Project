
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

print("Starting before-and-after data quality comparison...")

# ------------------------------------------------
# 1. PRODUCT DATA COMPARISON
# ------------------------------------------------

raw_products = pd.read_csv(
    RAW_DIR / "product_info.csv"
)

clean_products = pd.read_csv(
    PROCESSED_DIR / "products_preprocessed.csv"
)

product_results = []

for column in raw_products.columns:

    before = raw_products[column].isna().sum()

    after = (
        clean_products[column].isna().sum()
        if column in clean_products.columns
        else "Column not found"
    )

    product_results.append({
        "dataset": "products",
        "column": column,
        "missing_before": before,
        "missing_after": after
    })

product_report = pd.DataFrame(product_results)

# ------------------------------------------------
# 2. REVIEW DATA COMPARISON
# ------------------------------------------------

review_file_raw = RAW_DIR / "reviews_combined.csv"
review_file_clean = PROCESSED_DIR / "reviews_preprocessed.csv"

review_missing_before = {}
review_missing_after = {}

review_columns = [
    "skin_type",
    "skin_tone",
    "eye_color",
    "hair_color",
    "helpfulness",
    "is_recommended",
    "review_title",
    "review_text"
]

print("\nChecking raw review data...")

for chunk in pd.read_csv(
    review_file_raw,
    chunksize=100000,
    dtype={"author_id": "string", "product_id": "string"}
):

    for column in review_columns:
        if column in chunk.columns:
            review_missing_before[column] = (
                review_missing_before.get(column, 0)
                + chunk[column].isna().sum()
            )

print("Checking processed review data...")

for chunk in pd.read_csv(
    review_file_clean,
    chunksize=100000,
    dtype={"author_id": "string", "product_id": "string"},
    low_memory=False
):

    for column in review_columns:
        if column in chunk.columns:
            review_missing_after[column] = (
                review_missing_after.get(column, 0)
                + chunk[column].isna().sum()
            )

review_results = []

for column in review_columns:

    review_results.append({
        "dataset": "reviews",
        "column": column,
        "missing_before": review_missing_before.get(column, 0),
        "missing_after": review_missing_after.get(column, 0)
    })

review_report = pd.DataFrame(review_results)

# ------------------------------------------------
# 3. COMBINE AND SAVE RESULTS
# ------------------------------------------------

final_report = pd.concat(
    [product_report, review_report],
    ignore_index=True
)

output_file = OUTPUT_DIR / "before_after_quality_comparison.csv"

final_report.to_csv(output_file, index=False)

print("\n========== QUALITY COMPARISON ==========")
print(final_report.to_string(index=False))

print("\nReport saved to:", output_file)
print("DATA QUALITY COMPARISON COMPLETED")
