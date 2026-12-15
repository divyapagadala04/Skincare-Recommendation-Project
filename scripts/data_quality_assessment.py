import pandas as pd

# 1. Load dataset
file_path = "data/reviews_combined.csv"
df = pd.read_csv(
    file_path,
    low_memory=False,
    dtype={"author_id": "string"}
)

print("Dataset loaded successfully!")

# 2. Missing values
print("\n--- MISSING VALUE ANALYSIS ---")
print(df.isnull().sum())

# 3. Duplicate records
print("\n--- DUPLICATE ANALYSIS ---")
print("Exact duplicates:", df.duplicated().sum())

print("Repeated author-product combinations:",
      df.duplicated(subset=["author_id", "product_id"]).sum())

# 4. Invalid ratings
print("\n--- RATING VALIDATION ---")
invalid_ratings = df[~df["rating"].between(1, 5)]
print("Invalid rating records:", len(invalid_ratings))

# 5. Skin types
print("\n--- SKIN TYPE ANALYSIS ---")
print(df["skin_type"].value_counts(dropna=False))

# 6. Review dates
print("\n--- DATE VALIDATION ---")
dates = pd.to_datetime(df["submission_time"], errors="coerce")
print("Invalid or missing dates:", dates.isna().sum())
print("Earliest review:", dates.min())
print("Latest review:", dates.max())

# 7. Invalid prices
print("\n--- PRICE VALIDATION ---")
invalid_prices = df[df["price_usd"] <= 0]
print("Invalid price records:", len(invalid_prices))