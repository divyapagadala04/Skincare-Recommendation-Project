import pandas as pd

# Load the dataset
file_path = "data/reviews_combined.csv"

df = pd.read_csv(
    file_path,
    nrows=10000,
    low_memory=False,
    dtype={"author_id": "string"}
)

print("\nDATASET LOADED SUCCESSFULLY")

print("\nFIRST FIVE ROWS")
print(df.head())

print("\nLAST FIVE ROWS")
print(df.tail())

print("\nDATASET SHAPE")
print(df.shape)

print("\nDATASET INFORMATION")
df.info()

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nMISSING VALUE PERCENTAGES")
print(df.isnull().mean() * 100)
