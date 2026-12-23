
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "visualizations"
OUTPUT_DIR.mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(12, 16))

ax.set_xlim(0, 12)
ax.set_ylim(0, 18)
ax.axis("off")

steps = [
    ("1. RAW DATA COLLECTION",
     "Product catalogue and customer reviews"),
    ("2. INITIAL DATA AUDIT",
     "Missing values, duplicates, invalid values"),
    ("3. MISSING VALUE HANDLING",
     "Unknown labels and missingness indicators"),
    ("4. DUPLICATE INSPECTION",
     "Identify exact duplicates and repeated pairs"),
    ("5. OUTLIER DETECTION",
     "IQR analysis and preservation decisions"),
    ("6. DATA STANDARDIZATION",
     "Text cleaning, date parsing, numeric conversion"),
    ("7. NUMERICAL NORMALIZATION",
     "Min-Max scaling of selected product features"),
    ("8. PIPELINE VALIDATION",
     "Record counts, missing values, conversion checks"),
    ("9. PREPROCESSED DATA",
     "Cleaned product and review datasets")
]

box_width = 8
box_height = 1.15
x_position = 2

y_positions = [
    16.1, 14.2, 12.3, 10.4, 8.5,
    6.6, 4.7, 2.8, 0.9
]

for i, (title, description) in enumerate(steps):

    y = y_positions[i]

    box = FancyBboxPatch(
        (x_position, y),
        box_width,
        box_height,
        boxstyle="round,pad=0.12",
        linewidth=1.5
    )

    ax.add_patch(box)

    ax.text(
        x_position + box_width / 2,
        y + 0.76,
        title,
        ha="center",
        va="center",
        fontsize=11,
        fontweight="bold"
    )

    ax.text(
        x_position + box_width / 2,
        y + 0.34,
        description,
        ha="center",
        va="center",
        fontsize=9
    )

    if i < len(steps) - 1:

        ax.annotate(
            "",
            xy=(6, y_positions[i + 1] + box_height),
            xytext=(6, y - 0.12),
            arrowprops=dict(
                arrowstyle="->",
                linewidth=1.5
            )
        )

ax.set_title(
    "Week 3: Data Cleaning and Preprocessing Pipeline",
    fontsize=15,
    fontweight="bold",
    pad=20
)

plt.tight_layout()

output_path = OUTPUT_DIR / "week3_preprocessing_flowchart.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Pipeline flowchart created successfully!")
print("Saved at:", output_path)
