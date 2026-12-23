
import pandas as pd

file_path = "data/processed/reviews_preprocessed.csv"

profile_columns = [
    "skin_type",
    "skin_tone",
    "eye_color",
    "hair_color"
]

indicator_columns = [
    "helpfulness_missing",
    "recommendation_missing"
]

total_records = 0
missing_values = {col: 0 for col in profile_columns}
indicator_totals = {col: 0 for col in indicator_columns}
index_column_found = False
columns_checked = False

print("Checking review preprocessing results...\n")

for chunk in pd.read_csv(file_path, chunksize=100000):

    total_records += len(chunk)

    if not columns_checked:
        index_column_found = "Unnamed: 0" in chunk.columns

        print("Required columns present:")

        for col in profile_columns + indicator_columns:
            print(col, ":", col in chunk.columns)

        columns_checked = True

    for col in profile_columns:
        if col in chunk.columns:
            missing_values[col] += chunk[col].isna().sum()

    for col in indicator_columns:
        if col in chunk.columns:
            indicator_totals[col] += chunk[col].sum()

print("\n========== REVIEW VALIDATION ==========")

print("Total records:", total_records)
print("Unnamed index column found:", index_column_found)

print("\nProfile missing values:")
for col, count in missing_values.items():
    print(col, ":", count)

print("\nMissingness indicator totals:")
for col, count in indicator_totals.items():
    print(col, ":", count)

print("\nREVIEW VALIDATION COMPLETED")
