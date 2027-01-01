
from pathlib import Path
import pandas as pd
from scipy.stats import pearsonr, spearmanr, f_oneway, chi2_contingency

# --------------------------------------------------
# 1. DATASET PATHS
# --------------------------------------------------

WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PRODUCT_FILE = WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
REVIEW_FILE = WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"


# --------------------------------------------------
# 2. LOAD PRODUCT DATASET
# --------------------------------------------------

print("\nLoading product dataset...")

products = pd.read_csv(PRODUCT_FILE)

print("Product dataset loaded:", products.shape)


# --------------------------------------------------
# 3. LOAD REVIEW DATASET IN CHUNKS
# --------------------------------------------------

print("\nLoading review dataset...")

review_parts = []

for chunk in pd.read_csv(
    REVIEW_FILE,
    usecols=["rating", "skin_type", "is_recommended"],
    dtype={
        "rating": "Int64",
        "skin_type": "string",
        "is_recommended": "float64"
    },
    chunksize=100000
):
    review_parts.append(chunk)

reviews = pd.concat(review_parts, ignore_index=True)

print("Review dataset loaded:", reviews.shape)


# --------------------------------------------------
# 4. STATISTICAL ANALYSIS
# --------------------------------------------------

print("\n========== STATISTICAL ANALYSIS ==========")


# TEST 1: PEARSON CORRELATION
# Relationship between product price and rating

price_data = products[
    ["price_usd", "rating"]
].dropna()

pearson_corr, pearson_p = pearsonr(
    price_data["price_usd"],
    price_data["rating"]
)

print("\n1. Pearson Correlation: Price vs Rating")
print("Correlation:", round(pearson_corr, 4))
print("P-value:", pearson_p)


# TEST 2: SPEARMAN CORRELATION
# Relationship between product popularity and rating

popularity_data = products[
    ["loves_count", "rating"]
].dropna()

spearman_corr, spearman_p = spearmanr(
    popularity_data["loves_count"],
    popularity_data["rating"]
)

print("\n2. Spearman Correlation: Popularity vs Rating")
print("Correlation:", round(spearman_corr, 4))
print("P-value:", spearman_p)


# TEST 3: ONE-WAY ANOVA
# Compare average ratings across skin types

skin_reviews = reviews[
    reviews["skin_type"].notna()
    & (reviews["skin_type"] != "unknown")
]

groups = [
    group["rating"].dropna().astype(float).to_numpy()
    for _, group in skin_reviews.groupby("skin_type")
]

anova_stat, anova_p = f_oneway(*groups)

print("\n3. One-Way ANOVA: Ratings by Skin Type")
print("F-statistic:", round(anova_stat, 4))
print("P-value:", anova_p)


# TEST 4: CHI-SQUARE TEST
# Association between skin type and recommendation

recommendation_data = reviews[
    reviews["skin_type"].notna()
    & (reviews["skin_type"] != "unknown")
    & reviews["is_recommended"].notna()
]

contingency_table = pd.crosstab(
    recommendation_data["skin_type"],
    recommendation_data["is_recommended"]
)

chi2_stat, chi2_p, dof, expected = chi2_contingency(
    contingency_table
)

print("\n4. Chi-Square: Skin Type vs Recommendation")
print("Chi-square statistic:", round(chi2_stat, 4))
print("Degrees of freedom:", dof)
print("P-value:", chi2_p)


# --------------------------------------------------
# 5. FINAL SUMMARY
# --------------------------------------------------

print("\n========== FINAL SUMMARY ==========")

print("Pearson correlation:", round(pearson_corr, 4))
print("Spearman correlation:", round(spearman_corr, 4))
print("ANOVA p-value:", anova_p)
print("Chi-square p-value:", chi2_p)

print("\nStatistical analysis completed successfully!")
