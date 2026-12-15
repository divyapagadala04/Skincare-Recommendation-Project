# Dataset Documentation

## Project Dataset

This project uses the publicly available **Sephora Products and Skincare Reviews** dataset from Kaggle.

**Source:** https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews

## Source Files

The original dataset contains the following files:

- `product_info.csv` – Product catalogue containing product IDs, names, brands, categories, prices, ingredients and ratings.
- `reviews_0-250.csv`
- `reviews_250-500.csv`
- `reviews_500-750.csv`
- `reviews_750-1250.csv`
- `reviews_1250-end.csv`

The five review files were combined during preprocessing.

## Processed Datasets

- `reviews_combined.csv` – Combined customer review records.
- `merged_skincare_reviews.csv` – Review records joined with the product catalogue using `product_id`.

## Dataset Overview

| Description | Records |
|---|---:|
| Product catalogue | 8,494 |
| Combined reviews | 1,094,411 |
| Unique products represented in reviews | 2,351 |

The review records cover the period from 28 August 2008 to 21 March 2023.

## Data Preparation

The following preparation steps were performed:

1. Loaded and combined the five review files.
2. Standardised the author ID data type.
3. Merged review records with the product catalogue using `product_id`.
4. Validated the merge using a many-to-one relationship check.
5. Examined missing values, duplicate records, invalid ratings, dates and prices.
6. Filtered and explored skincare-related records for the initial analysis.

All 1,094,411 review records matched a product ID in the product catalogue during the merge.

## Data Quality Considerations

Some product and review attributes contain missing values. In particular, sale prices, value prices, variation details and certain customer profile fields are incomplete.

The review dataset also contains an imbalance in customer skin-type representation, with combination skin accounting for the largest share of records. These limitations are considered during the analysis and will be addressed during further model development.

## Dataset Availability

The CSV files are maintained locally and are not included in the GitHub repository. Users wishing to reproduce the analysis should obtain the original dataset from Kaggle and follow its applicable licence and usage conditions.