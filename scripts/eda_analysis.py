
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder for charts
os.makedirs("eda_outputs", exist_ok=True)

# Load merged dataset
df = pd.read_csv(
    "data/merged_skincare_reviews.csv",
    low_memory=False
)

print("EDA DATASET LOADED!")
print("Total records:", len(df))

# 1. Review rating distribution
print("\n--- REVIEW RATING DISTRIBUTION ---")
print(df["rating_review"].value_counts().sort_index())

df["rating_review"].value_counts().sort_index().plot(
    kind="bar",
    title="Customer Review Rating Distribution"
)
plt.xlabel("Rating")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.savefig("eda_outputs/rating_distribution.png")
plt.close()

# 2. Skin type distribution
print("\n--- SKIN TYPE DISTRIBUTION ---")
print(df["skin_type"].value_counts(dropna=False))

skin_counts = df["skin_type"].fillna("Missing").value_counts()

skin_counts.plot(
    kind="bar",
    title="Customer Skin Type Distribution"
)
plt.xlabel("Skin Type")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.savefig("eda_outputs/skin_type_distribution.png")
plt.close()

# 3. Average rating by skin type
print("\n--- AVERAGE RATING BY SKIN TYPE ---")

skin_rating = df.groupby("skin_type")["rating_review"].agg(
    ["mean", "count"]
)

print(skin_rating)

skin_rating["mean"].plot(
    kind="bar",
    title="Average Product Rating by Skin Type"
)
plt.xlabel("Skin Type")
plt.ylabel("Average Rating")
plt.tight_layout()
plt.savefig("eda_outputs/average_rating_by_skin_type.png")
plt.close()

# 4. Product price distribution
print("\n--- PRODUCT PRICE DISTRIBUTION ---")

product_data = df.drop_duplicates("product_id")

print(product_data["price_usd_catalog"].describe())

product_data["price_usd_catalog"].plot(
    kind="hist",
    bins=30,
    title="Skincare Product Price Distribution"
)
plt.xlabel("Price (USD)")
plt.ylabel("Number of Products")
plt.tight_layout()
plt.savefig("eda_outputs/product_price_distribution.png")
plt.close()

print("\nEDA COMPLETED!")
print("Four charts saved inside eda_outputs folder.")
