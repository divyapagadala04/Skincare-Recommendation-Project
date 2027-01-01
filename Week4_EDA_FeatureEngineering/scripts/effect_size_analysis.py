
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.stats import f_oneway, chi2_contingency

# -----------------------------------------
# 1. DATASET PATHS
# -----------------------------------------

WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PRODUCT_FILE = WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
REVIEW_FILE = WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"


# -----------------------------------------
# 2. LOAD DATA
# -----------------------------------------

print("Loading product dataset...")

products = pd.read_csv(PRODUCT_FILE)

print("Product dataset:", products.shape)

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

print("Review dataset:", reviews.shape)


# -----------------------------------------
# 3. ANOVA EFFECT SIZE (ETA SQUARED)
# -----------------------------------------

print("\n========== ANOVA EFFECT SIZE ==========")

skin_reviews = reviews[
    reviews["skin_type"].notna()
    & (reviews["skin_type"] != "unknown")
    & reviews["rating"].notna()
].copy()

groups = [
    group["rating"].astype(float).to_numpy()
    for _, group in skin_reviews.groupby("skin_type")
]

f_stat, anova_p = f_oneway(*groups)

grand_mean = skin_reviews["rating"].mean()

ss_between = sum(
    len(group) * (group.mean() - grand_mean) ** 2
    for group in groups
)

ss_total = (
    (skin_reviews["rating"] - grand_mean) ** 2
).sum()

eta_squared = ss_between / ss_total if ss_total > 0 else np.nan

print("F-statistic:", round(f_stat, 4))
print("P-value:", anova_p)
print("Eta-squared:", round(eta_squared, 6))

if eta_squared < 0.01:
    print("Effect interpretation: Negligible")
elif eta_squared < 0.06:
    print("Effect interpretation: Small")
elif eta_squared < 0.14:
    print("Effect interpretation: Medium")
else:
    print("Effect interpretation: Large")


# -----------------------------------------
# 4. CHI-SQUARE EFFECT SIZE (CRAMER'S V)
# -----------------------------------------

print("\n========== CHI-SQUARE EFFECT SIZE ==========")

recommendation_data = reviews[
    reviews["skin_type"].notna()
    & (reviews["skin_type"] != "unknown")
    & reviews["is_recommended"].notna()
].copy()

contingency_table = pd.crosstab(
    recommendation_data["skin_type"],
    recommendation_data["is_recommended"]
)

chi2_stat, chi2_p, dof, expected = chi2_contingency(
    contingency_table
)

n = contingency_table.to_numpy().sum()
rows, columns = contingency_table.shape

minimum_dimension = min(rows - 1, columns - 1)

cramers_v = (
    np.sqrt(chi2_stat / (n * minimum_dimension))
    if n > 0 and minimum_dimension > 0
    else np.nan
)

print("Chi-square statistic:", round(chi2_stat, 4))
print("P-value:", chi2_p)
print("Cramer's V:", round(cramers_v, 6))

if cramers_v < 0.10:
    print("Association strength: Very weak")
elif cramers_v < 0.20:
    print("Association strength: Weak")
elif cramers_v < 0.40:
    print("Association strength: Moderate")
else:
    print("Association strength: Strong")


# -----------------------------------------
# 5. FINAL SUMMARY
# -----------------------------------------

print("\n========== EFFECT SIZE SUMMARY ==========")

print("ANOVA Eta-squared:", round(eta_squared, 6))
print("Chi-square Cramer's V:", round(cramers_v, 6))

print("\nEffect size analysis completed successfully!")
