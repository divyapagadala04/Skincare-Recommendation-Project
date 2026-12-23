# Week 3 – Data Cleaning and Preprocessing Pipeline

## Project Overview

This project focuses on developing a structured data cleaning and preprocessing pipeline for a personalized skincare product recommendation system. It uses product information and customer review data from the Sephora dataset.

The main objective is to identify data quality issues, handle missing values, inspect duplicates and outliers, standardize inconsistent fields, and prepare numerical features for further analysis and machine learning.

## Dataset

The project uses the [Sephora Products and Skincare Reviews dataset](https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews).

- Product records: 8,494
- Customer review records: 1,094,411
- Product columns: 27
- Review columns: 19

Raw and processed CSV datasets are maintained locally and excluded from GitHub because of their large file sizes.

## Key Preprocessing Activities

1. **Data quality audit:** Examined missing values, invalid values and duplicate records.
2. **Missing-value handling:** Replaced missing customer profile categories with an `Unknown` label and introduced missingness indicators for selected fields.
3. **Duplicate inspection:** Checked exact duplicate reviews and repeated author-product combinations without removing legitimate repeated reviews.
4. **Outlier analysis:** Used the Interquartile Range (IQR) method to identify unusual numerical values. Valid premium products and genuine customer ratings were preserved.
5. **Data standardization:** Cleaned text fields, standardized category values and converted dates and numerical columns.
6. **Numerical normalization:** Applied Min-Max scaling to selected product features.
7. **Pipeline validation:** Checked record counts, conversion errors, required fields and missing-value treatment.

## Project Structure

```text
Week3_DataCleaning/
├── data/
│   ├── raw/
│   └── processed/
├── scripts/
├── outputs/
├── visualizations/
└── docs/
    └── Week3_Report.docx
```

## Tools and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- SQLite
- python-docx

## Main Results

- Preserved all 8,494 product records.
- Preserved all 1,094,411 review records.
- Found no exact duplicate review rows in the complete review dataset.
- Standardized selected customer profile fields and handled missing values using field-specific methods.
- Removed the unreliable `Unnamed: 0` index-like column.
- Completed numerical conversion without reported conversion errors in the integrated pipeline.
- Generated before-and-after quality comparisons and preprocessing visualizations.

## Reproducibility

The Python scripts used for auditing, cleaning, normalization, validation and visualization are available in the `scripts` folder.

To reproduce the pipeline, place the required source CSV files in `data/raw/` using the expected filenames and run:

```powershell
python scripts/preprocessing_pipeline.py
```

Additional scripts are available for individual audit and analysis stages.

## Limitations and Future Improvements

The source dataset contains products from multiple beauty categories, not only skincare. Some optional product and review fields have substantial missingness. Future improvements could include ingredient-level standardization, more advanced outlier treatment, train-test-aware scaling and additional external data enrichment.

## Deliverable

The detailed methodology, findings, preprocessing decisions, validation results and pipeline flowchart are documented in `docs/Week3_Report.docx`.