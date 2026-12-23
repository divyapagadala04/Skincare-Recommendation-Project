
import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load product dataset
products = pd.read_csv(
    RAW_DIR / "product_info.csv",
    low_memory=False
)

# Numerical fields selected for outlier analysis
numerical_columns = [
    "price_usd",
    "rating",
    "reviews",
    "loves_count"
]

results = []

print("\n" + "=" * 65)
print("OUTLIER DETECTION USING IQR METHOD")
print("=" * 65)

for column in numerical_columns:

    data = products[column].dropna()

    # Calculate quartiles
    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)

    IQR = Q3 - Q1

    # Calculate boundaries
    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    # Identify outliers
    outliers = data[
        (data < lower_limit) |
        (data > upper_limit)
    ]

    results.append({
        "column": column,
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "lower_limit": lower_limit,
        "upper_limit": upper_limit,
        "outlier_count": len(outliers),
        "outlier_percentage": (
            len(outliers) / len(data) * 100
        )
    })

    print(f"\nColumn: {column}")
    print(f"Q1: {Q1:.2f}")
    print(f"Q3: {Q3:.2f}")
    print(f"IQR: {IQR:.2f}")
    print(f"Lower limit: {lower_limit:.2f}")
    print(f"Upper limit: {upper_limit:.2f}")
    print(f"Outlier count: {len(outliers)}")
    print(f"Outlier percentage: {len(outliers) / len(data) * 100:.2f}%")

# Save results
outlier_report = pd.DataFrame(results)

outlier_report.to_csv(
    OUTPUT_DIR / "outlier_detection_report.csv",
    index=False
)

print("\nOutlier detection completed.")
print("Report saved in outputs folder.")
