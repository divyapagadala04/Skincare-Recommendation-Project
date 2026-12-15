# Personalized Skincare Product Recommendation System

## Project Overview

This project explores how data science techniques can help customers discover suitable skincare products based on product attributes, customer reviews and skin-type preferences.

The project uses Python for data collection preparation, data processing, data quality assessment and exploratory data analysis (EDA). It aims to establish a foundation for developing a personalized skincare recommendation system.

## Project Objectives

- Explore skincare product information and customer reviews.
- Understand customer ratings and skin-type preferences.
- Identify missing values, inconsistencies and potential data biases.
- Analyse product attributes such as ingredients, categories and prices.
- Prepare data for personalized recommendation development.
- Define suitable evaluation methods for future recommendation models.

## Dataset Information

The primary dataset used in this project is:

**Sephora Products and Skincare Reviews**

Source: https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews

The dataset contains product information and customer reviews. The product catalogue includes 8,494 products, while the combined review dataset contains 1,094,411 records.

The analysis focuses on skincare products and their associated customer reviews.

The original CSV datasets are not included in this repository. Refer to the dataset source and its licence for download and usage conditions.

## Technologies and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
Skincare-Recommendation-Project/
│
├── data/
│   └── README.md
│
├── scripts/
│   ├── combine_reviews.py
│   ├── explore_reviews.py
│   ├── data_quality_assessment.py
│   ├── analyze_products.py
│   ├── merge_datasets.py
│   └── eda_analysis.py
│
├── eda_outputs/
│   ├── rating_distribution.png
│   ├── skin_type_distribution.png
│   ├── average_rating_by_skin_type.png
│   └── product_price_distribution.png
│
├── docs/
│   └── Week2_Report.docx
│
├── README.md
└── .gitignore
```

## Work Completed

- Explored the product catalogue and review datasets.
- Combined multiple review CSV files into one dataset.
- Performed initial data quality checks.
- Merged customer reviews with product information using product IDs.
- Filtered the data for skincare-related analysis.
- Examined customer ratings, skin-type distribution and product prices.
- Generated four exploratory data analysis visualizations.
- Prepared a data sourcing strategy and initial recommendation evaluation plan.

## Key Initial Findings

- Product catalogue contains 8,494 products.
- Combined review dataset contains 1,094,411 records.
- A total of 2,351 distinct products have associated reviews.
- Combination skin represents approximately 49.75% of review records with known skin type.
- Five-star reviews form the largest rating group.
- Missing values and imbalanced representation were identified as important data-quality considerations.

## Future Work

The next stage will focus on developing and evaluating recommendation approaches, including:

- Popularity-based recommendations.
- Content-based recommendations using product attributes.
- Hybrid recommendation approaches.
- Cold-start recommendation evaluation.
- Recommendation ranking and catalogue coverage assessment.

## Project Documentation

The Week 2 report is available in the `docs/` folder. It covers data sourcing, dataset assessment, exploratory analysis, preprocessing strategies, potential biases and planned evaluation methods.

## Author

**Pagadala Divya**