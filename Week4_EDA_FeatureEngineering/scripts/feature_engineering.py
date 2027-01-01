
from pathlib import Path
import pandas as pd
import numpy as np

# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PROJECT_DIR = Path(
    r"C:\Yuva_Internship\Week4_EDA_FeatureEngineering"
)

PRODUCT_FILE = (
    WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
)

REVIEW_FILE = (
    WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"
)

OUTPUT_DIR = PROJECT_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ENGINEERED_PRODUCT_FILE = (
    OUTPUT_DIR / "products_feature_engineered.csv"
)

ENGINEERED_REVIEW_FILE = (
    OUTPUT_DIR / "reviews_feature_engineered.csv"
)


# ==========================================================
# 2. CHECK INPUT FILES
# ==========================================================

print("\n========== FEATURE ENGINEERING PIPELINE ==========")

if not PRODUCT_FILE.exists():
    raise FileNotFoundError(f"Product file not found: {PRODUCT_FILE}")

if not REVIEW_FILE.exists():
    raise FileNotFoundError(f"Review file not found: {REVIEW_FILE}")


# ==========================================================
# 3. PRODUCT FEATURE ENGINEERING
# ==========================================================

print("\n========== PRODUCT FEATURE ENGINEERING ==========")

products = pd.read_csv(PRODUCT_FILE)

print("Original product dataset:", products.shape)

# Convert numerical columns safely

numeric_columns = [
    "price_usd",
    "rating",
    "reviews",
    "loves_count",
    "price_usd_normalized",
    "loves_count_normalized",
    "reviews_normalized",
    "rating_normalized"
]

for column in numeric_columns:
    if column in products.columns:
        products[column] = pd.to_numeric(
            products[column],
            errors="coerce"
        )


# ----------------------------------------------------------
# FEATURE 1: PRICE CATEGORY
# ----------------------------------------------------------

q1 = products["price_usd"].quantile(0.25)
q3 = products["price_usd"].quantile(0.75)

products["price_category"] = pd.cut(
    products["price_usd"],
    bins=[-np.inf, q1, q3, np.inf],
    labels=["Budget", "Mid-range", "Premium"],
    include_lowest=True
)

print("\nPrice category distribution:")
print(products["price_category"].value_counts(dropna=False))


# ----------------------------------------------------------
# FEATURE 2: POPULARITY CATEGORY
# ----------------------------------------------------------

products["popularity_category"] = pd.qcut(
    products["loves_count"].rank(method="first", pct=True),
    q=3,
    labels=["Low", "Medium", "High"]
)

print("\nPopularity category distribution:")
print(products["popularity_category"].value_counts())


# ----------------------------------------------------------
# FEATURE 3: RATING CATEGORY
# ----------------------------------------------------------

products["rating_category"] = pd.cut(
    products["rating"],
    bins=[-np.inf, 3, 4, np.inf],
    labels=["Low", "Average", "High"]
)

print("\nRating category distribution:")
print(products["rating_category"].value_counts(dropna=False))


# ----------------------------------------------------------
# FEATURE 4: IMPROVED PRODUCT POPULARITY SCORE
# ----------------------------------------------------------

popularity_columns = [
    "loves_count_normalized",
    "reviews_normalized"
]

# Identify missing popularity information

products["popularity_data_missing"] = (
    products[popularity_columns]
    .isna()
    .any(axis=1)
    .astype(int)
)

# Calculate the average using available values.
# Missing values are not automatically treated as zero.

products["product_popularity_score"] = (
    products[popularity_columns].mean(axis=1)
)

print("\nPopularity data missing indicator:")
print(products["popularity_data_missing"].value_counts())

print(
    "Missing popularity scores:",
    products["product_popularity_score"].isna().sum()
)


# ----------------------------------------------------------
# FEATURE 5: PRICE PER REVIEW
# ----------------------------------------------------------

products["price_per_review"] = np.where(
    products["reviews"] > 0,
    products["price_usd"] / products["reviews"],
    np.nan
)

print("\nPrice per review feature created.")


# ----------------------------------------------------------
# SAVE ENGINEERED PRODUCT DATASET
# ----------------------------------------------------------

products.to_csv(
    ENGINEERED_PRODUCT_FILE,
    index=False
)

print("\nProduct feature engineering completed.")
print("Engineered product dataset:", products.shape)
print("Saved:", ENGINEERED_PRODUCT_FILE)


# ==========================================================
# 4. CUSTOMER ACTIVITY CALCULATION
# ==========================================================

print("\n========== CUSTOMER ACTIVITY CALCULATION ==========")

# First pass: Count reviews for each customer.
# Read in chunks to reduce memory usage.

customer_review_counts = {}

for chunk in pd.read_csv(
    REVIEW_FILE,
    usecols=["author_id"],
    dtype={"author_id": "string"},
    chunksize=100000
):

    counts = chunk["author_id"].dropna().value_counts()

    for author_id, count in counts.items():

        customer_review_counts[author_id] = (
            customer_review_counts.get(author_id, 0) + int(count)
        )

print(
    "Unique customers identified:",
    len(customer_review_counts)
)


# ==========================================================
# 5. REVIEW FEATURE ENGINEERING
# ==========================================================

print("\n========== REVIEW FEATURE ENGINEERING ==========")

# Second pass: Create review-level features.

review_chunks = []

processed_rows = 0

for chunk in pd.read_csv(
    REVIEW_FILE,
    dtype={"author_id": "string"},
    chunksize=100000
):

    # ------------------------------------------------------
    # FEATURE 1: REVIEW LENGTH
    # ------------------------------------------------------

    chunk["review_length"] = (
        chunk["review_text"]
        .fillna("")
        .astype(str)
        .str.split()
        .str.len()
    )

    # ------------------------------------------------------
    # FEATURE 2: CUSTOMER ACTIVITY
    # ------------------------------------------------------

    chunk["customer_activity"] = (
        chunk["author_id"]
        .map(customer_review_counts)
        .fillna(0)
        .astype(int)
    )

    # ------------------------------------------------------
    # FEATURE 3: RATING-BASED SENTIMENT CATEGORY
    # ------------------------------------------------------

    chunk["review_sentiment_category"] = pd.cut(
        pd.to_numeric(chunk["rating"], errors="coerce"),
        bins=[-np.inf, 2, 3, np.inf],
        labels=["Negative", "Neutral", "Positive"]
    )

    review_chunks.append(chunk)

    processed_rows += len(chunk)

    print(
        f"Processed {processed_rows:,} review records..."
    )


# ----------------------------------------------------------
# COMBINE AND SAVE REVIEW DATASET
# ----------------------------------------------------------

reviews = pd.concat(
    review_chunks,
    ignore_index=True
)

reviews.to_csv(
    ENGINEERED_REVIEW_FILE,
    index=False
)

print("\nReview feature engineering completed.")

print("Engineered review dataset:", reviews.shape)

print("\nReview sentiment distribution:")
print(
    reviews["review_sentiment_category"]
    .value_counts(dropna=False)
)

print("\nReview length statistics:")
print(reviews["review_length"].describe())


# ==========================================================
# 6. FINAL SUMMARY
# ==========================================================

print("\n========== FINAL FEATURE ENGINEERING SUMMARY ==========")

print("Original product rows: 8,494")
print("Engineered product rows:", len(products))

print("Original review rows:", processed_rows)
print("Engineered review rows:", len(reviews))

print("\nNew product features:")
print(
    [
        "price_category",
        "popularity_category",
        "rating_category",
        "popularity_data_missing",
        "product_popularity_score",
        "price_per_review"
    ]
)

print("\nNew review features:")
print(
    [
        "review_length",
        "customer_activity",
        "review_sentiment_category"
    ]
)

print("\nProduct output:", ENGINEERED_PRODUCT_FILE)
print("Review output:", ENGINEERED_REVIEW_FILE)

print("\nFeature engineering pipeline completed successfully!")

