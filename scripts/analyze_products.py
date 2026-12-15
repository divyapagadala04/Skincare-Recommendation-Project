import pandas as pd

# Load product dataset
df = pd.read_csv("data/product_info.csv", low_memory=False)

print("PRODUCT DATASET LOADED SUCCESSFULLY!")

# 1. Dataset size
print("\n--- DATASET OVERVIEW ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Column information
print("\n--- COLUMN INFORMATION ---")
print(df.info())

# 3. Missing values
print("\n--- MISSING VALUE ANALYSIS ---")
missing = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": df.isnull().mean() * 100
})

print(missing.sort_values(
    by="Missing_Percentage",
    ascending=False
))

# 4. Duplicate products
print("\n--- DUPLICATE ANALYSIS ---")
print("Duplicate product IDs:",
      df["product_id"].duplicated().sum())

# 5. Product categories
print("\n--- PRODUCT CATEGORY DISTRIBUTION ---")
print(df["primary_category"].value_counts())

# 6. Product price analysis
print("\n--- PRICE ANALYSIS ---")
print(df["price_usd"].describe())

# 7. Product ratings
print("\n--- PRODUCT RATING ANALYSIS ---")
print(df["rating"].describe())

# 8. Top 10 brands
print("\n--- TOP 10 BRANDS ---")
print(df["brand_name"].value_counts().head(10))

print("\nPRODUCT ANALYSIS COMPLETED!")