
from pathlib import Path
import pandas as pd

# Week 4 project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Week 3 processed dataset location
WEEK3_DIR = Path(
    r"C:\Users\DIVYA\OneDrive\Documents\Week2_DataScience\Week3_DataCleaning"
)

PRODUCT_FILE = WEEK3_DIR / "data" / "processed" / "products_preprocessed.csv"
REVIEW_FILE = WEEK3_DIR / "data" / "processed" / "reviews_preprocessed.csv"

def inspect_file(file_path, dataset_name, sample_rows=5):
    print("\n" + "=" * 60)
    print(f"DATASET: {dataset_name}")
    print("=" * 60)

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return

    df = pd.read_csv(file_path, nrows=sample_rows)

    print("\nSample shape:", df.shape)
    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nFirst 5 records:")
    print(df.head())

    print("\nMissing values in sample:")
    print(df.isnull().sum())


if __name__ == "__main__":
    inspect_file(PRODUCT_FILE, "Products Preprocessed")
    inspect_file(REVIEW_FILE, "Reviews Preprocessed")
