
import pandas as pd
from pathlib import Path

# Step 1: Locate the data folder
data_folder = Path("data")

# Step 2: List the five review files
review_files = [
    "reviews_0-250.csv",
    "reviews_250-500.csv",
    "reviews_500-750.csv",
    "reviews_750-1250.csv",
    "reviews_1250-end.csv"
]

# Step 3: Create the output file path
output_file = data_folder / "reviews_combined.csv"

# Step 4: Remove old output file if it exists
if output_file.exists():
    output_file.unlink()

# Step 5: Combine files in smaller chunks
first_chunk = True

for filename in review_files:

    file_path = data_folder / filename

    print("Processing:", filename)

    for chunk in pd.read_csv(
        file_path,
        chunksize=100000,
        low_memory=False
    ):

        chunk.to_csv(
            output_file,
            mode="w" if first_chunk else "a",
            header=first_chunk,
            index=False
        )

        first_chunk = False

# Step 6: Verify the combined file
total_rows = 0

for chunk in pd.read_csv(
    output_file,
    chunksize=100000,
    low_memory=False,
    dtype={"author_id": "string"}
):
    total_rows += len(chunk)

print("\nCombining completed!")
print("Total rows:", total_rows)
print("Output file:", output_file)
