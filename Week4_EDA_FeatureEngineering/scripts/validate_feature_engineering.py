
from pathlib import Path
import pandas as pd
import numpy as np

# --------------------------------------------------
# 1. FILE PATHS
# --------------------------------------------------

WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PROJECT_DIR = Path(
    r"C:\Yuva_Internship\Week4_EDA_FeatureEngineering"
)

ORIGINAL_PRODUCT_FILE = (
    WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
)

ORIGINAL_REVIEW_FILE = (
    WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"
)

ENGINEERED_PRODUCT_FILE = (
    PROJECT_DIR / "outputs" / "products_feature_engineered.csv"
)

ENGINEERED_REVIEW_FILE = (
    PROJECT_DIR / "outputs" / "reviews_feature_engineered.csv"
)

OUTPUT_DIR = PROJECT_DIR / "outputs"


# --------------------------------------------------
# 2. INITIALIZE VALIDATION
# --------------------------------------------------

print("\n========== FEATURE ENGINEERING VALIDATION ==========")

validation_results = []


def record_result(check_name, status, details):
    validation_results.append({
        "Validation Check": check_name,
        "Status": status,
        "Details": details
    })

    print(f"{check_name}: {status}")
    print(details)
    print("-" * 60)


# --------------------------------------------------
# 3. CHECK FILE EXISTENCE
# --------------------------------------------------

print("\n1. CHECKING FILE EXISTENCE")

files = {
    "Original product": ORIGINAL_PRODUCT_FILE,
    "Original review": ORIGINAL_REVIEW_FILE,
    "Engineered product": ENGINEERED_PRODUCT_FILE,
    "Engineered review": ENGINEERED_REVIEW_FILE
}

all_files_exist = True

for name, file_path in files.items():

    exists = file_path.exists()

    print(f"{name}: {'FOUND' if exists else 'NOT FOUND'}")

    if not exists:
        all_files_exist = False

if not all_files_exist:
    raise FileNotFoundError(
        "One or more required dataset files are missing."
    )


# --------------------------------------------------
# 4. VALIDATE PRODUCT DATASET
# --------------------------------------------------

print("\n2. VALIDATING PRODUCT DATASET")

original_products = pd.read_csv(ORIGINAL_PRODUCT_FILE)

engineered_products = pd.read_csv(ENGINEERED_PRODUCT_FILE)

print("Original product shape:", original_products.shape)
print("Engineered product shape:", engineered_products.shape)

# Row count validation

row_match = len(original_products) == len(engineered_products)

record_result(
    "Product row count",
    "PASS" if row_match else "FAIL",
    f"Original: {len(original_products)}, "
    f"Engineered: {len(engineered_products)}"
)

# Product ID validation

if "product_id" in original_products.columns:

    original_ids = set(original_products["product_id"].dropna())

    engineered_ids = set(engineered_products["product_id"].dropna())

    id_match = original_ids == engineered_ids

    record_result(
        "Product ID preservation",
        "PASS" if id_match else "FAIL",
        f"Original unique IDs: {len(original_ids)}, "
        f"Engineered unique IDs: {len(engineered_ids)}"
    )

# Required feature validation

product_features = [
    "price_category",
    "popularity_category",
    "rating_category",
    "product_popularity_score",
    "price_per_review"
]

missing_product_features = [
    feature for feature in product_features
    if feature not in engineered_products.columns
]

record_result(
    "Product feature existence",
    "PASS" if not missing_product_features else "FAIL",
    f"Missing features: {missing_product_features}"
)

# Duplicate validation

product_duplicates = engineered_products.duplicated().sum()

record_result(
    "Product duplicate records",
    "PASS" if product_duplicates == 0 else "CHECK",
    f"Duplicate rows: {product_duplicates}"
)

# Validate category values

expected_price_categories = {
    "Budget", "Mid-range", "Premium"
}

actual_price_categories = set(
    engineered_products["price_category"].dropna().astype(str)
)

price_category_valid = actual_price_categories.issubset(
    expected_price_categories
)

record_result(
    "Price category values",
    "PASS" if price_category_valid else "FAIL",
    f"Found categories: {actual_price_categories}"
)

expected_popularity_categories = {
    "Low", "Medium", "High"
}

actual_popularity_categories = set(
    engineered_products["popularity_category"].dropna().astype(str)
)

popularity_category_valid = actual_popularity_categories.issubset(
    expected_popularity_categories
)

record_result(
    "Popularity category values",
    "PASS" if popularity_category_valid else "FAIL",
    f"Found categories: {actual_popularity_categories}"
)

expected_rating_categories = {
    "Low", "Average", "High"
}

actual_rating_categories = set(
    engineered_products["rating_category"].dropna().astype(str)
)

rating_category_valid = actual_rating_categories.issubset(
    expected_rating_categories
)

record_result(
    "Rating category values",
    "PASS" if rating_category_valid else "FAIL",
    f"Found categories: {actual_rating_categories}"
)

# Numeric feature validation

for feature in [
    "product_popularity_score",
    "price_per_review"
]:

    values = pd.to_numeric(
        engineered_products[feature],
        errors="coerce"
    )

    invalid_count = (
        engineered_products[feature].notna()
        & values.isna()
    ).sum()

    negative_count = (values.dropna() < 0).sum()

    valid = invalid_count == 0 and negative_count == 0

    record_result(
        f"{feature} validation",
        "PASS" if valid else "FAIL",
        f"Invalid values: {invalid_count}, "
        f"Negative values: {negative_count}"
    )


# --------------------------------------------------
# 5. VALIDATE REVIEW DATASET IN CHUNKS
# --------------------------------------------------

print("\n3. VALIDATING REVIEW DATASET")

original_review_rows = 0
engineered_review_rows = 0

review_duplicate_count = 0

missing_feature_counts = {
    "review_length": 0,
    "customer_activity": 0,
    "review_sentiment_category": 0
}

negative_review_length = 0
negative_customer_activity = 0

invalid_review_length = 0
invalid_customer_activity = 0

sentiment_categories = set()

original_reader = pd.read_csv(
    ORIGINAL_REVIEW_FILE,
    usecols=["author_id", "rating", "review_text"],
    dtype={"author_id": "string"},
    chunksize=100000
)

engineered_reader = pd.read_csv(
    ENGINEERED_REVIEW_FILE,
    usecols=[
        "author_id",
        "rating",
        "review_text",
        "review_length",
        "customer_activity",
        "review_sentiment_category"
    ],
    dtype={"author_id": "string"},
    chunksize=100000
)

for original_chunk, engineered_chunk in zip(
    original_reader,
    engineered_reader
):

    original_review_rows += len(original_chunk)
    engineered_review_rows += len(engineered_chunk)

    # Validate original values are preserved

    for column in ["author_id", "rating", "review_text"]:

        original_values = original_chunk[column].fillna("<MISSING>").astype(str)

        engineered_values = engineered_chunk[column].fillna("<MISSING>").astype(str)

        if not original_values.equals(engineered_values):
            print(f"WARNING: Original values changed in {column}")

    # Count missing engineered features

    for feature in missing_feature_counts:

        missing_feature_counts[feature] += (
            engineered_chunk[feature].isna().sum()
        )

    # Check review length

    review_length = pd.to_numeric(
        engineered_chunk["review_length"],
        errors="coerce"
    )

    invalid_review_length += (
        engineered_chunk["review_length"].notna()
        & review_length.isna()
    ).sum()

    negative_review_length += (
        review_length.dropna() < 0
    ).sum()

    # Check customer activity

    customer_activity = pd.to_numeric(
        engineered_chunk["customer_activity"],
        errors="coerce"
    )

    invalid_customer_activity += (
        engineered_chunk["customer_activity"].notna()
        & customer_activity.isna()
    ).sum()

    negative_customer_activity += (
        customer_activity.dropna() < 0
    ).sum()

    # Collect sentiment categories

    sentiment_categories.update(
        engineered_chunk["review_sentiment_category"]
        .dropna()
        .astype(str)
        .unique()
    )

# Validate review row count

review_row_match = (
    original_review_rows == engineered_review_rows
)

record_result(
    "Review row count",
    "PASS" if review_row_match else "FAIL",
    f"Original: {original_review_rows}, "
    f"Engineered: {engineered_review_rows}"
)

# Validate missing values in engineered features

print("\nMissing engineered feature values:")

for feature, count in missing_feature_counts.items():

    print(f"{feature}: {count:,}")

# Missing review length is allowed for blank review text.
# Missing sentiment is allowed for missing ratings.

# Validate numerical features

record_result(
    "Review length validity",
    "PASS" if (
        invalid_review_length == 0
        and negative_review_length == 0
    ) else "FAIL",
    f"Invalid: {invalid_review_length}, "
    f"Negative: {negative_review_length}"
)

record_result(
    "Customer activity validity",
    "PASS" if (
        invalid_customer_activity == 0
        and negative_customer_activity == 0
    ) else "FAIL",
    f"Invalid: {invalid_customer_activity}, "
    f"Negative: {negative_customer_activity}"
)

# Validate sentiment categories

expected_sentiments = {
    "Negative", "Neutral", "Positive"
}

sentiment_valid = sentiment_categories.issubset(
    expected_sentiments
)

record_result(
    "Sentiment category validity",
    "PASS" if sentiment_valid else "FAIL",
    f"Found categories: {sentiment_categories}"
)


# --------------------------------------------------
# 6. SAVE VALIDATION REPORT
# --------------------------------------------------

print("\n4. SAVING VALIDATION REPORT")

validation_df = pd.DataFrame(validation_results)

report_file = OUTPUT_DIR / "feature_engineering_validation_report.csv"

validation_df.to_csv(
    report_file,
    index=False
)

print("Validation report saved:", report_file)


# --------------------------------------------------
# 7. FINAL SUMMARY
# --------------------------------------------------

print("\n========== FINAL VALIDATION SUMMARY ==========")

print(validation_df.to_string(index=False))

failed_checks = (
    validation_df["Status"] == "FAIL"
).sum()

print("\nTotal checks:", len(validation_df))
print("Failed checks:", failed_checks)

if failed_checks == 0:
    print("\nFeature engineering validation completed.")
    print("Review any CHECK statuses separately.")
else:
    print("\nValidation completed with failures.")
    print("Please investigate the failed checks.")

print("\nValidation process finished!")
