
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

REVIEW_FILE = RAW_DIR / "reviews_combined.csv"
DB_FILE = OUTPUT_DIR / "duplicate_check_temp.db"

# Remove an incomplete temporary database from an earlier run
if DB_FILE.exists():
    DB_FILE.unlink()

connection = sqlite3.connect(DB_FILE)

# Create a table that stores hashes as TEXT
connection.execute("""
    CREATE TABLE review_hashes (
        row_hash TEXT
    )
""")

print("Starting complete review duplicate audit...")

total_rows = 0

for chunk in pd.read_csv(
    REVIEW_FILE,
    chunksize=50000,
    low_memory=False,
    dtype={"author_id": "string"}
):

    total_rows += len(chunk)

    # Generate a hash for each complete row
    row_hashes = pd.util.hash_pandas_object(
        chunk,
        index=False
    )

    # Convert unsigned hashes to strings for SQLite
    hash_df = pd.DataFrame({
        "row_hash": row_hashes.map(str)
    })

    hash_df.to_sql(
        "review_hashes",
        connection,
        if_exists="append",
        index=False
    )

    print(f"Processed {total_rows:,} records...")

# Count duplicate rows across all chunks
result = connection.execute("""
    SELECT COALESCE(SUM(total - 1), 0)
    FROM (
        SELECT COUNT(*) AS total
        FROM review_hashes
        GROUP BY row_hash
        HAVING COUNT(*) > 1
    )
""").fetchone()

exact_duplicates = int(result[0])

# Save the result
duplicate_summary = pd.DataFrame([{
    "total_review_records": total_rows,
    "exact_duplicate_rows": exact_duplicates
}])

duplicate_summary.to_csv(
    OUTPUT_DIR / "duplicate_summary.csv",
    index=False
)

connection.close()

# Delete temporary database
DB_FILE.unlink(missing_ok=True)

print("\nDuplicate audit results")
print("-----------------------")
print("Total review records:", total_rows)
print("Exact duplicate rows:", exact_duplicates)

print("\nDuplicate summary saved successfully.")
