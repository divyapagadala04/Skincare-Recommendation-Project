
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "products_standardized.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "products_normalized.csv"
REPORT_FILE = REPORT_DIR / "normalization_summary.csv"

print("=" * 55)
print("NUMERICAL NORMALIZATION")
print("=" * 55)

# ==========================================
# 2. LOAD STANDARDIZED PRODUCT DATA
# ==========================================

df = pd.read_csv(INPUT_FILE)

print("\nOriginal records:", len(df))

# Features selected for normalization
features = [
    "price_usd",
    "loves_count",
    "reviews",
    "rating"
]

# ==========================================
# 3. APPLY MIN-MAX NORMALIZATION
# ==========================================

print("\nApplying Min-Max normalization...")

summary = []

for column in features:

    # Convert values to numeric safely
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    original_missing = int(df[column].isna().sum())

    minimum = df[column].min()
    maximum = df[column].max()

    normalized_column = column + "_normalized"

    if pd.isna(minimum) or pd.isna(maximum):
        raise ValueError(
            f"No valid numeric values found in {column}"
        )

    if maximum == minimum:
        df[normalized_column] = 0.0
    else:
        df[normalized_column] = (
            (df[column] - minimum) /
            (maximum - minimum)
        )

    normalized_min = df[normalized_column].min()
    normalized_max = df[normalized_column].max()

    # Validate normalized values
    valid_values = df[normalized_column].dropna()

    if not valid_values.between(0, 1).all():
        raise ValueError(
            f"Normalization validation failed for {column}"
        )

    summary.append({
        "Feature": column,
        "Original Minimum": minimum,
        "Original Maximum": maximum,
        "Normalized Minimum": normalized_min,
        "Normalized Maximum": normalized_max,
        "Missing Values Preserved": original_missing,
        "Validation": "Passed"
    })

    print(
        f"{column}: {normalized_min:.2f} to "
        f"{normalized_max:.2f} | "
        f"Missing: {original_missing}"
    )

# ==========================================
# 4. SAVE NORMALIZED DATASET
# ==========================================

df.to_csv(OUTPUT_FILE, index=False)

print("\nNormalized dataset saved:", OUTPUT_FILE.name)

# ==========================================
# 5. SAVE NORMALIZATION REPORT
# ==========================================

summary_df = pd.DataFrame(summary)

summary_df.to_csv(
    REPORT_FILE,
    index=False
)

print("Normalization report saved:", REPORT_FILE.name)

# ==========================================
# 6. FINAL VALIDATION
# ==========================================

print("\nFINAL VALIDATION")
print("-" * 55)

print("Original record count: 8,494")
print("Normalized record count:", len(df))

if len(df) != 8494:
    raise ValueError("Record count validation failed.")

print("\nNormalized feature statistics:")

print(
    df[
        [feature + "_normalized" for feature in features]
    ].describe()
)

print("\nNormalization summary:")
print(summary_df.to_string(index=False))

print("\n" + "=" * 55)
print("NORMALIZATION COMPLETED SUCCESSFULLY")
print("=" * 55)
