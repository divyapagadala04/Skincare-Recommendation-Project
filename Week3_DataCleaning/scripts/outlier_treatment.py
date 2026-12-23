
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"

outlier_report = pd.read_csv(
    OUTPUT_DIR / "outlier_detection_report.csv"
)

decisions = {
    "price_usd": (
        "Preserve legitimate premium products. "
        "Flag extreme prices for investigation."
    ),
    "rating": (
        "Preserve all valid ratings between 1 and 5. "
        "Low ratings represent genuine customer feedback."
    ),
    "reviews": (
        "Preserve high review counts because they may "
        "represent popular products."
    ),
    "loves_count": (
        "Preserve high values because they indicate "
        "customer interest and product popularity."
    )
}

outlier_report["treatment_decision"] = (
    outlier_report["column"].map(decisions)
)

outlier_report.to_csv(
    OUTPUT_DIR / "outlier_treatment_decisions.csv",
    index=False
)

print("Outlier treatment decisions saved successfully.")
print("\nTreatment summary:")
print(
    outlier_report[
        ["column", "outlier_count", "treatment_decision"]
    ].to_string(index=False)
)
