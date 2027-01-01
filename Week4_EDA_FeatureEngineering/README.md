

\# Week 4 - Exploratory Data Analysis and Feature Engineering



\## Project Overview



This folder contains the Week 4 work completed as part of the Yuva Data Science with Python Analyst Internship.



The project focuses on exploring skincare product and customer review datasets and preparing additional features that can support the development of a personalized skincare product recommendation system.



\## Objectives



\- Understand product and customer review data through exploratory analysis.

\- Study product prices, ratings, categories and popularity.

\- Examine relationships between product characteristics and customer ratings.

\- Analyse rating patterns across different skin types.

\- Perform statistical tests and interpret effect sizes.

\- Create useful product-level and review-level features.

\- Validate the engineered datasets.



\## Tools and Libraries



\- Python 3

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- SciPy

\- Scikit-learn



\## Project Structure



```text

Week4\_EDA\_FeatureEngineering/

│

├── docs/

│   └── Week4\_Report.docx

│

├── outputs/

│   ├── category\_average\_rating.csv

│   ├── category\_price\_summary.csv

│   ├── eda\_category\_price\_findings.csv

│   ├── eda\_category\_rating\_findings.csv

│   ├── eda\_correlation\_findings.csv

│   ├── eda\_findings\_summary.txt

│   ├── eda\_sentiment\_findings.csv

│   ├── eda\_skin\_type\_findings.csv

│   ├── feature\_engineering\_validation\_report.csv

│   ├── products\_feature\_engineered.csv

│   ├── reviews\_feature\_engineered.csv

│   └── skin\_type\_rating\_summary.csv

│

├── scripts/

│   ├── basic\_eda.py

│   ├── bivariate\_eda.py

│   ├── dataset\_profile.py

│   ├── eda\_findings\_summary.py

│   ├── effect\_size\_analysis.py

│   ├── feature\_engineering.py

│   ├── inspect\_datasets.py

│   ├── multivariate\_eda.py

│   ├── statistical\_analysis.py

│   └── validate\_feature\_engineering.py

│

└── visualizations/

&#x20;   └── EDA charts and plots

```



\## Exploratory Data Analysis



The analysis covered:



1\. Product price distribution.

2\. Product category distribution.

3\. Customer review rating distribution.

4\. Price and rating relationship.

5\. Popularity and rating relationship.

6\. Average ratings across skin types.

7\. Correlation analysis.

8\. Category-level price and rating comparisons.

9\. Rating distribution across skin types.



\## Statistical Findings



\- Price and rating showed a very weak positive correlation.

\- Popularity and rating showed a very weak negative association.

\- Reviews and product popularity had a stronger positive correlation.

\- Skin-type rating differences were small in practical terms.

\- Statistical significance was considered alongside effect sizes.



\## Feature Engineering



\### Product-level features



Six additional features were created:



\- `price\_category`

\- `popularity\_category`

\- `rating\_category`

\- `popularity\_data\_missing`

\- `product\_popularity\_score`

\- `price\_per\_review`



\### Review-level features



Three additional features were created:



\- `review\_length`

\- `customer\_activity`

\- `review\_sentiment\_category`



The sentiment category is derived from star ratings and is not an NLP-based sentiment prediction.



\## Validation



The validation script completed 13 checks with:



\- Product rows preserved: 8,494

\- Engineered review rows preserved: 1,094,411

\- Product IDs preserved: 8,494 unique IDs

\- Validation failures: 0



\## Limitations



\- Customer ratings are concentrated toward higher values.

\- Some product categories have small sample sizes.

\- Skin-type information is not evenly distributed.

\- Popularity does not necessarily indicate product quality.

\- Customer activity requires time-aware calculation before predictive modelling.

\- Further formula-level and leakage checks are needed before model training.



\## Outcome



Week 4 completed the exploratory analysis, statistical review and feature engineering stages. The engineered datasets provide a starting point for the next stage of the personalized skincare recommendation project.



