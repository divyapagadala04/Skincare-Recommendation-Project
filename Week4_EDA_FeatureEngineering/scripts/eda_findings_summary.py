
from pathlib import Path
import pandas as pd

# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

PROJECT_DIR = Path(
    r"C:\Yuva_Internship\Week4_EDA_FeatureEngineering"
)

OUTPUT_DIR = PROJECT_DIR / "outputs"
VISUALIZATION_DIR = PROJECT_DIR / "visualizations"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================================
# 2. LOAD ANALYSIS RESULTS
# ==========================================================

print("\n========== WEEK 4 EDA FINDINGS SUMMARY ==========")

product_file = OUTPUT_DIR / "products_feature_engineered.csv"
review_file = OUTPUT_DIR / "reviews_feature_engineered.csv"

products = pd.read_csv(product_file)

reviews = pd.read_csv(
    review_file,
    usecols=[
        "rating",
        "skin_type",
        "is_recommended",
        "review_length",
        "review_sentiment_category"
    ]
)

print("\nDataset dimensions:")
print("Products:", products.shape)
print("Reviews:", reviews.shape)


# ==========================================================
# 3. PRODUCT PRICING ANALYSIS
# ==========================================================

print("\n========== PRODUCT PRICING INSIGHTS ==========")

price_summary = products["price_usd"].describe()

print(price_summary)

category_price = (
    products.groupby("primary_category", observed=True)["price_usd"]
    .agg(["mean", "median", "count"])
    .sort_values("mean", ascending=False)
    .round(2)
)

print("\nAverage price by category:")
print(category_price)


# ==========================================================
# 4. PRODUCT RATING ANALYSIS
# ==========================================================

print("\n========== PRODUCT RATING INSIGHTS ==========")

rating_summary = products["rating"].describe()

print(rating_summary)

category_rating = (
    products.groupby("primary_category", observed=True)["rating"]
    .agg(["mean", "count"])
    .sort_values("mean", ascending=False)
    .round(3)
)

print("\nAverage rating by category:")
print(category_rating)


# ==========================================================
# 5. PRODUCT POPULARITY ANALYSIS
# ==========================================================

print("\n========== PRODUCT POPULARITY INSIGHTS ==========")

popularity_summary = products[
    ["loves_count", "reviews", "product_popularity_score"]
].describe().round(3)

print(popularity_summary)

popularity_correlation = products[
    ["price_usd", "rating", "reviews", "loves_count", "child_count"]
].corr(method="pearson")

print("\nProduct correlation matrix:")
print(popularity_correlation.round(3))


# ==========================================================
# 6. CUSTOMER SKIN TYPE ANALYSIS
# ==========================================================

print("\n========== SKIN TYPE ANALYSIS ==========")

skin_summary = (
    reviews.groupby("skin_type", dropna=False)["rating"]
    .agg(["count", "mean", "median", "std"])
    .round(3)
)

print(skin_summary)


# ==========================================================
# 7. REVIEW SENTIMENT ANALYSIS
# ==========================================================

print("\n========== REVIEW SENTIMENT INSIGHTS ==========")

sentiment_counts = (
    reviews["review_sentiment_category"]
    .value_counts(dropna=False)
)

print(sentiment_counts)

sentiment_percentages = (
    reviews["review_sentiment_category"]
    .value_counts(normalize=True, dropna=False) * 100
).round(2)

print("\nSentiment percentages:")
print(sentiment_percentages)


# ==========================================================
# 8. REVIEW LENGTH ANALYSIS
# ==========================================================

print("\n========== REVIEW LENGTH ANALYSIS ==========")

print(reviews["review_length"].describe().round(2))


# ==========================================================
# 9. STATISTICAL FINDINGS
# ==========================================================

print("\n========== STATISTICAL FINDINGS ==========")

print("Pearson correlation: Price vs Rating = 0.0567")
print("Spearman correlation: Popularity vs Rating = -0.0515")
print("ANOVA F-statistic = 50.5293")
print("ANOVA p-value = 1.2041873659176835e-32")
print("ANOVA eta-squared = 0.000154")
print("Chi-square statistic = 163.4321")
print("Chi-square p-value = 3.329726122198502e-35")
print("Cramer's V = 0.013421")

print("\nInterpretation:")
print(
    "Price and rating have a very weak positive relationship."
)

print(
    "Popularity and rating have a very weak negative relationship."
)

print(
    "Skin type groups show statistically significant rating "
    "differences, but the effect size is negligible."
)

print(
    "Skin type and recommendation show a statistically "
    "significant but very weak association."
)


# ==========================================================
# 10. VISUALIZATION FILE VERIFICATION
# ==========================================================

print("\n========== VISUALIZATION VERIFICATION ==========")

visualization_files = [
    "average_rating_by_skin_type.png",
    "category_average_price.png",
    "category_average_rating.png",
    "correlation_heatmap.png",
    "customer_rating_distribution.png",
    "popularity_price_category.png",
    "popularity_vs_rating.png",
    "price_vs_rating.png",
    "product_category_distribution.png",
    "product_price_distribution.png",
    "skin_type_rating_boxplot.png"
]

missing_visualizations = []

for filename in visualization_files:

    file_path = VISUALIZATION_DIR / filename

    if file_path.exists():
        print("FOUND:", filename)
    else:
        print("MISSING:", filename)
        missing_visualizations.append(filename)


# ==========================================================
# 11. SAVE FINDINGS TABLES
# ==========================================================

category_price.to_csv(
    OUTPUT_DIR / "eda_category_price_findings.csv"
)

category_rating.to_csv(
    OUTPUT_DIR / "eda_category_rating_findings.csv"
)

skin_summary.to_csv(
    OUTPUT_DIR / "eda_skin_type_findings.csv"
)

popularity_correlation.to_csv(
    OUTPUT_DIR / "eda_correlation_findings.csv"
)

sentiment_counts.to_csv(
    OUTPUT_DIR / "eda_sentiment_findings.csv",
    header=["review_count"]
)


# ==========================================================
# 12. SAVE TEXT SUMMARY
# ==========================================================

summary_file = OUTPUT_DIR / "eda_findings_summary.txt"

with open(summary_file, "w", encoding="utf-8") as file:

    file.write("WEEK 4 - EDA FINDINGS SUMMARY\n")
    file.write("=" * 55 + "\n\n")

    file.write(f"Product dataset shape: {products.shape}\n")
    file.write(f"Review dataset shape: {reviews.shape}\n\n")

    file.write("PRODUCT PRICE BY CATEGORY\n")
    file.write(category_price.to_string())
    file.write("\n\n")

    file.write("PRODUCT RATING BY CATEGORY\n")
    file.write(category_rating.to_string())
    file.write("\n\n")

    file.write("SKIN TYPE RATING SUMMARY\n")
    file.write(skin_summary.to_string())
    file.write("\n\n")

    file.write("PRODUCT CORRELATION MATRIX\n")
    file.write(popularity_correlation.to_string())
    file.write("\n\n")

    file.write("REVIEW SENTIMENT COUNTS\n")
    file.write(sentiment_counts.to_string())
    file.write("\n\n")

    file.write("STATISTICAL FINDINGS\n")
    file.write("Pearson price-rating correlation: 0.0567\n")
    file.write("Spearman popularity-rating correlation: -0.0515\n")
    file.write("ANOVA eta-squared: 0.000154\n")
    file.write("Chi-square Cramer's V: 0.013421\n\n")

    file.write("LIMITATIONS\n")
    file.write(
        "- Rating-based sentiment is not NLP sentiment analysis.\n"
    )
    file.write(
        "- Statistical associations do not establish causation.\n"
    )
    file.write(
        "- Repeated reviews may violate independence assumptions.\n"
    )
    file.write(
        "- Small product categories require cautious interpretation.\n"
    )
    file.write(
        "- Customer activity calculated over the complete dataset "
        "may introduce temporal leakage in prediction.\n"
    )

    file.write("\nVISUALIZATION CHECK\n")

    if missing_visualizations:
        file.write("Missing files:\n")
        file.write("\n".join(missing_visualizations))
    else:
        file.write("All 11 expected visualizations are available.\n")


# ==========================================================
# 13. FINAL STATUS
# ==========================================================

print("\n========== SUMMARY GENERATION COMPLETED ==========")

print("Generated files:")

print("1. eda_category_price_findings.csv")
print("2. eda_category_rating_findings.csv")
print("3. eda_skin_type_findings.csv")
print("4. eda_correlation_findings.csv")
print("5. eda_sentiment_findings.csv")
print("6. eda_findings_summary.txt")

print("\nText summary saved:", summary_file)

if missing_visualizations:
    print("\nWARNING: Some visualization files are missing.")
else:
    print("\nAll 11 visualizations verified successfully.")

print("\nEDA findings summary completed!")
