
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REVIEW_FILE = BASE_DIR / "data" / "raw" / "reviews_combined.csv"

print("Checking repeated index values...")

df = pd.read_csv(
    REVIEW_FILE,
    usecols=[
        "Unnamed: 0",
        "author_id",
        "product_id",
        "submission_time",
        "rating"
    ]
)

# Select records where the index value is repeated
repeated = df[df["Unnamed: 0"].isin([0, 33334])]

print("\nRECORDS WITH REPEATED INDEX VALUES")
print("----------------------------------")
print(repeated.to_string(index=False))

print("\nREPEATED INDEX SUMMARY")
print("----------------------")
print(
    repeated.groupby("Unnamed: 0").agg(
        record_count=("Unnamed: 0", "size"),
        unique_authors=("author_id", "nunique"),
        unique_products=("product_id", "nunique"),
        unique_dates=("submission_time", "nunique")
    )
)
