
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PRODUCT_FILE = RAW_DIR / "product_info.csv"
REVIEW_FILE = RAW_DIR / "reviews_combined.csv"


# --------------------------------------------------
# 1. AUDIT PRODUCT DATASET
# --------------------------------------------------

print("\n" + "=" * 65)
print("PRODUCT DATA QUALITY AUDIT")
print("=" * 65)

products = pd.read_csv(PRODUCT_FILE, low_memory=False)

product_missing = pd.DataFrame({
    "column": products.columns,
    "missing_count": products.isnull().sum().values,
    "missing_percentage": (
        products.isnull().mean().values * 100
    ).round(2)
})

product_missing.to_csv(
    OUTPUT_DIR / "product_missing_values_before.csv",
    index=False
)

print("Total product records:", len(products))
print("Total product columns:", len(products.columns))
print("Exact duplicate rows:", products.duplicated().sum())
print("Duplicate product IDs:", products["product_id"].duplicated().sum())
print("\nProduct missing values:")
print(product_missing.to_string(index=False))

del products


# --------------------------------------------------
# 2. AUDIT REVIEW DATASET IN CHUNKS
# --------------------------------------------------

print("\n" + "=" * 65)
print("REVIEW DATA QUALITY AUDIT")
print("=" * 65)

total_rows = 0
missing_counts = {}
invalid_ratings = 0
invalid_prices = 0
invalid_dates = 0
missing_product_ids = 0
exact_duplicate_rows = 0

for chunk in pd.read_csv(
    REVIEW_FILE,
    chunksize=100000,
    low_memory=False,
    dtype={"author_id": "string"}
):

    total_rows += len(chunk)

    # Count missing values
    for column in chunk.columns:
        missing_counts[column] = (
            missing_counts.get(column, 0)
            + chunk[column].isnull().sum()
        )

    # Invalid rating values
    invalid_ratings += (
        ~chunk["rating"].between(1, 5)
    ).sum()

    # Invalid or non-positive prices
    invalid_prices += (
        chunk["price_usd"].notna()
        & (chunk["price_usd"] <= 0)
    ).sum()

    # Invalid dates
    dates = pd.to_datetime(
        chunk["submission_time"],
        errors="coerce"
    )

    invalid_dates += (
        chunk["submission_time"].notna()
        & dates.isna()
    ).sum()

    # Missing product identifiers
    missing_product_ids += chunk["product_id"].isna().sum()

    # Exact duplicate rows within each chunk
    exact_duplicate_rows += chunk.duplicated().sum()


review_missing = pd.DataFrame({
    "column": list(missing_counts.keys()),
    "missing_count": list(missing_counts.values())
})

review_missing["missing_percentage"] = (
    review_missing["missing_count"] / total_rows * 100
).round(2)

review_missing.to_csv(
    OUTPUT_DIR / "review_missing_values_before.csv",
    index=False
)

print("Total review records:", total_rows)
print("\nReview missing values:")
print(review_missing.to_string(index=False))

print("\nInvalid value summary:")
print("Ratings outside 1-5:", invalid_ratings)
print("Prices zero or below:", invalid_prices)
print("Invalid dates:", invalid_dates)
print("Missing product IDs:", missing_product_ids)
print("Duplicate rows within individual chunks:", exact_duplicate_rows)

print("\nAudit completed successfully.")
print("Audit reports saved in the outputs folder.")
