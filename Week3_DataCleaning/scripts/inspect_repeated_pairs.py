
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "outputs"

REVIEW_FILE = RAW_DIR / "reviews_combined.csv"
DB_FILE = OUTPUT_DIR / "repeated_pairs_temp.db"

if DB_FILE.exists():
    DB_FILE.unlink()

connection = sqlite3.connect(DB_FILE)

connection.execute("""
    CREATE TABLE author_product_counts (
        author_id TEXT,
        product_id TEXT,
        review_count INTEGER,
        PRIMARY KEY (author_id, product_id)
    )
""")

total_rows = 0

print("Checking repeated customer-product combinations...")

for chunk in pd.read_csv(
    REVIEW_FILE,
    chunksize=50000,
    low_memory=False,
    dtype={"author_id": "string"}
):

    total_rows += len(chunk)

    pair_counts = (
        chunk.groupby(
            ["author_id", "product_id"],
            dropna=False
        )
        .size()
        .reset_index(name="review_count")
    )

    records = [
        (
            str(row.author_id),
            str(row.product_id),
            int(row.review_count)
        )
        for row in pair_counts.itertuples(index=False)
    ]

    connection.executemany("""
        INSERT INTO author_product_counts
        VALUES (?, ?, ?)
        ON CONFLICT(author_id, product_id)
        DO UPDATE SET
        review_count = review_count + excluded.review_count
    """, records)

    connection.commit()

    print(f"Processed {total_rows:,} records...")


result = connection.execute("""
    SELECT
        COUNT(*) AS unique_combinations,
        SUM(CASE WHEN review_count > 1 THEN 1 ELSE 0 END)
            AS repeated_combinations,
        SUM(CASE WHEN review_count > 1
            THEN review_count - 1 ELSE 0 END)
            AS additional_reviews
    FROM author_product_counts
""").fetchone()

summary = pd.DataFrame([{
    "total_review_records": total_rows,
    "unique_author_product_combinations": result[0],
    "repeated_author_product_combinations": result[1],
    "additional_reviews_in_repeated_combinations": result[2]
}])

summary.to_csv(
    OUTPUT_DIR / "repeated_author_product_summary.csv",
    index=False
)

connection.close()
DB_FILE.unlink(missing_ok=True)

print("\nREPEATED COMBINATION RESULTS")
print("----------------------------")
print("Unique combinations:", result[0])
print("Repeated combinations:", result[1])
print("Additional reviews:", result[2])

print("\nSummary saved successfully.")
