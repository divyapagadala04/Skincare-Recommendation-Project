
import pandas as pd
from pathlib import Path

# =====================================================
# 1. PROJECT PATHS AND CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PRODUCT_FILE = RAW_DIR / "product_info.csv"
REVIEW_FILE = RAW_DIR / "reviews_combined.csv"

PRODUCT_OUTPUT = PROCESSED_DIR / "products_standardized.csv"
REVIEW_OUTPUT = PROCESSED_DIR / "reviews_standardized.csv"

CHUNK_SIZE = 100000

print("=" * 60)
print("SKINCARE DATA STANDARDIZATION PIPELINE")
print("=" * 60)


# =====================================================
# 2. STANDARDIZE PRODUCT DATASET
# =====================================================

print("\nSTEP 1: STANDARDIZING PRODUCT DATA")
print("-" * 60)

products = pd.read_csv(
    PRODUCT_FILE,
    dtype={"product_id": "string"}
)

product_initial_rows = len(products)

# Trim unwanted spaces from text columns
product_text_columns = products.select_dtypes(
    include=["object", "string"]
).columns

for column in product_text_columns:
    products[column] = products[column].str.strip()

# Standardize category labels
product_category_columns = [
    "primary_category",
    "secondary_category",
    "tertiary_category"
]

for column in product_category_columns:
    products[column] = products[column].str.lower()

# Convert numeric columns safely
product_numeric_columns = [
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

product_conversion_errors = {}

for column in product_numeric_columns:

    original_non_missing = products[column].notna()

    converted = pd.to_numeric(
        products[column],
        errors="coerce"
    )

    product_conversion_errors[column] = int(
        (original_non_missing & converted.isna()).sum()
    )

    products[column] = converted

# Save standardized product dataset
products.to_csv(
    PRODUCT_OUTPUT,
    index=False
)

print("Product standardization completed.")
print("Original records:", product_initial_rows)
print("Standardized records:", len(products))
print("Product columns:", len(products.columns))
print("Saved file:", PRODUCT_OUTPUT.name)


# =====================================================
# 3. STANDARDIZE REVIEW DATASET IN CHUNKS
# =====================================================

print("\nSTEP 2: STANDARDIZING REVIEW DATA")
print("-" * 60)

# Remove an older output if it exists
if REVIEW_OUTPUT.exists():
    REVIEW_OUTPUT.unlink()

total_review_rows = 0
total_conversion_errors = {}
index_column_found = False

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

review_category_columns = [
    "skin_tone",
    "eye_color",
    "skin_type",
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

for chunk_number, chunk in enumerate(
    pd.read_csv(
        REVIEW_FILE,
        chunksize=CHUNK_SIZE,
        dtype={
            "author_id": "string",
            "product_id": "string"
        }
    ),
    start=1
):

    chunk_rows_before = len(chunk)

    # ---------------------------------------------
    # Remove confirmed index artifact
    # ---------------------------------------------

    if "Unnamed: 0" in chunk.columns:
        chunk = chunk.drop(columns=["Unnamed: 0"])
        index_column_found = True

    # ---------------------------------------------
    # Trim unnecessary spaces
    # ---------------------------------------------

    for column in review_text_columns:

        if column in chunk.columns:
            chunk[column] = chunk[column].str.strip()

    # ---------------------------------------------
    # Standardize categorical values
    # ---------------------------------------------

    for column in review_category_columns:

        if column in chunk.columns:
            chunk[column] = chunk[column].str.lower()

    # ---------------------------------------------
    # Convert submission date
    # ---------------------------------------------

    chunk["submission_time"] = pd.to_datetime(
        chunk["submission_time"],
        errors="coerce"
    )

    # ---------------------------------------------
    # Convert numeric columns
    # ---------------------------------------------

    for column in review_numeric_columns:

        original_non_missing = chunk[column].notna()

        converted = pd.to_numeric(
            chunk[column],
            errors="coerce"
        )

        errors = int(
            (original_non_missing & converted.isna()).sum()
        )

        total_conversion_errors[column] = (
            total_conversion_errors.get(column, 0) + errors
        )

        chunk[column] = converted

    # ---------------------------------------------
    # Verify row count before writing
    # ---------------------------------------------

    if len(chunk) != chunk_rows_before:
        raise ValueError(
            f"Unexpected row count change in chunk {chunk_number}"
        )

    # ---------------------------------------------
    # Save standardized chunk
    # ---------------------------------------------

    chunk.to_csv(
        REVIEW_OUTPUT,
        mode="a",
        index=False,
        header=(chunk_number == 1)
    )

    total_review_rows += len(chunk)

    print(
        f"Processed chunk {chunk_number}: "
        f"{total_review_rows:,} records"
    )


# =====================================================
# 4. VALIDATE STANDARDIZED OUTPUTS
# =====================================================

print("\nSTEP 3: VALIDATING STANDARDIZED DATA")
print("-" * 60)

# Validate product data
if len(products) != product_initial_rows:
    raise ValueError("Product row count validation failed.")

# Validate review data
if total_review_rows != 1094411:
    raise ValueError(
        f"Review count mismatch. Found {total_review_rows:,} records."
    )

# Confirm removed index column
review_columns = pd.read_csv(
    REVIEW_OUTPUT,
    nrows=0
).columns.tolist()

if "Unnamed: 0" in review_columns:
    raise ValueError("Index artifact was not removed.")

if not REVIEW_OUTPUT.exists():
    raise FileNotFoundError("Standardized review output not found.")

# Create validation summary
validation_results = {
    "Dataset": [
        "Products",
        "Reviews"
    ],
    "Original Records": [
        product_initial_rows,
        total_review_rows
    ],
    "Standardized Records": [
        len(products),
        total_review_rows
    ],
    "Row Count Preserved": [
        len(products) == product_initial_rows,
        total_review_rows == 1094411
    ],
    "Index Artifact Removed": [
        "Not applicable",
        index_column_found and "Unnamed: 0" not in review_columns
    ]
}

validation_df = pd.DataFrame(validation_results)

validation_df.to_csv(
    OUTPUT_DIR / "standardization_validation.csv",
    index=False
)

# Save conversion error report
conversion_report = pd.DataFrame(
    [
        {"Dataset": "Products", "Column": column,
         "Conversion Errors": count}
        for column, count in product_conversion_errors.items()
    ] +
    [
        {"Dataset": "Reviews", "Column": column,
         "Conversion Errors": count}
        for column, count in total_conversion_errors.items()
    ]
)

conversion_report.to_csv(
    OUTPUT_DIR / "standardization_conversion_errors.csv",
    index=False
)


# =====================================================
# 5. FINAL SUMMARY
# =====================================================

print("\nSTEP 4: STANDARDIZATION SUMMARY")
print("-" * 60)

print("Product records:", f"{len(products):,}")
print("Review records:", f"{total_review_rows:,}")

print(
    "Index artifact removed:",
    "Yes" if index_column_found else "No"
)

print(
    "Review columns after standardization:",
    len(review_columns)
)

print("\nValidation results:")
print(validation_df.to_string(index=False))

print("\nConversion error report:")
print(conversion_report.to_string(index=False))

print("\nOutput files:")
print(PRODUCT_OUTPUT)
print(REVIEW_OUTPUT)
print(OUTPUT_DIR / "standardization_validation.csv")
print(OUTPUT_DIR / "standardization_conversion_errors.csv")

print("\n" + "=" * 60)
print("DATA STANDARDIZATION COMPLETED SUCCESSFULLY")
print("=" * 60)
