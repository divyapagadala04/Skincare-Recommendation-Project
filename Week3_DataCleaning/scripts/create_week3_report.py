
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# ---------------------------------------------------------
# PROJECT PATHS
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
VISUAL_DIR = BASE_DIR / "visualizations"
DOCS_DIR = BASE_DIR / "docs"

DOCS_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = DOCS_DIR / "Week3_Report.docx"

doc = Document()

# ---------------------------------------------------------
# DOCUMENT FORMATTING
# ---------------------------------------------------------

styles = doc.styles

styles["Normal"].font.name = "Calibri"
styles["Normal"].font.size = Pt(10.5)
styles["Normal"].paragraph_format.space_after = Pt(6)

for style_name in ["Heading 1", "Heading 2", "Heading 3"]:
    styles[style_name].font.name = "Calibri"
    styles[style_name].font.color.rgb = RGBColor(31, 78, 121)

styles["Heading 1"].font.size = Pt(16)
styles["Heading 2"].font.size = Pt(13)
styles["Heading 3"].font.size = Pt(11)

section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)
section.left_margin = Inches(0.8)
section.right_margin = Inches(0.8)

# Header
header = section.header.paragraphs[0]
header.text = "YUVA | DATA SCIENCE WITH PYTHON ANALYST INTERNSHIP"
header.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Footer
footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
footer.add_run("Week 3 – Data Cleaning and Preprocessing Pipeline")

# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------

def add_paragraph(text):
    doc.add_paragraph(text)


def add_bullet(text):
    doc.add_paragraph(text, style="List Bullet")


def add_number(text):
    doc.add_paragraph(text, style="List Number")


def add_table(headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, heading in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = str(heading)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

        shading = OxmlElement("w:shd")
        shading.set(qn("w:fill"), "1F4E79")
        cell._tc.get_or_add_tcPr().append(shading)

    for row_data in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row_data):
            cells[i].text = str(value)
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

    doc.add_paragraph()


def add_image(filename, caption, width=6.0):
    image_path = VISUAL_DIR / filename

    if image_path.exists():
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.add_run().add_picture(
            str(image_path), width=Inches(width)
        )

        cap = doc.add_paragraph(caption)
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in cap.runs:
            run.italic = True
            run.font.size = Pt(9)
    else:
        add_paragraph(
            f"[Visualization not found: {filename}. "
            "Please check the visualizations folder.]"
        )


def add_heading(text, level=1):
    doc.add_heading(text, level=level)


# ---------------------------------------------------------
# COVER PAGE
# ---------------------------------------------------------

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run(
    "\n\nDATA CLEANING AND\nPREPROCESSING PIPELINE DEVELOPMENT"
)
run.bold = True
run.font.size = Pt(23)
run.font.color.rgb = RGBColor(31, 78, 121)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
subtitle.add_run(
    "\nWeek 3 Internship Report\n\n"
    "Yuva – Data Science with Python Analyst Internship\n\n"
    "Project: Personalized Skincare Product Recommendation System\n\n"
    "Dataset: Sephora Products and Skincare Reviews"
)

doc.add_paragraph("\n\n")
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run(
    "Focus: Data auditing, missing-value treatment, "
    "outlier analysis, standardization, normalization "
    "and pipeline validation."
)

doc.add_page_break()

# ---------------------------------------------------------
# ABSTRACT
# ---------------------------------------------------------

add_heading("Abstract")

add_paragraph(
    "This report documents the development of a data cleaning and "
    "preprocessing workflow for the Personalized Skincare Product "
    "Recommendation System. The work uses the Sephora Products and "
    "Skincare Reviews dataset, which contains product catalogue "
    "information and more than one million customer review records."
)

add_paragraph(
    "The main objective was to examine the quality of the raw data, "
    "identify incomplete or inconsistent fields, inspect duplicate "
    "records and potential outliers, and prepare consistent datasets "
    "for subsequent exploratory analysis and recommendation modelling. "
    "The implementation used Python, pandas and NumPy, with "
    "matplotlib for visual reporting."
)

add_paragraph(
    "The final integrated pipeline retained all 8,494 product records "
    "and 1,094,411 review records. Profile fields were assigned an "
    "'unknown' category where information was unavailable, selected "
    "missingness indicators were created, an index-like review column "
    "was removed, and numerical product features were normalized. "
    "Valid extreme values and optional missing product attributes "
    "were preserved rather than being changed without sufficient evidence."
)

# ---------------------------------------------------------
# 1. INTRODUCTION
# ---------------------------------------------------------

add_heading("1. Introduction")

add_paragraph(
    "A recommendation system depends on the quality and consistency "
    "of the data supplied to it. Customer reviews, product details, "
    "ratings, prices and personal profile information may contain "
    "missing values, inconsistent text formats, repeated records or "
    "unusually large numerical values. If these issues are not examined, "
    "they can affect statistical analysis and model performance."
)

add_paragraph(
    "The previous project work focused on understanding the business "
    "problem and exploring the available product and review datasets. "
    "This week's work extends that foundation by developing a "
    "reproducible preprocessing workflow."
)

add_heading("1.1 Objectives", 2)

for item in [
    "Audit the raw product and review datasets.",
    "Measure missing values and inspect their possible impact.",
    "Identify exact duplicates and repeated customer-product combinations.",
    "Detect potential numerical outliers using the IQR method.",
    "Standardize text, categories, dates and numerical data types.",
    "Apply suitable missing-value treatment without inventing customer information.",
    "Normalize selected numerical product features.",
    "Validate record counts, conversion results and processed outputs.",
    "Document the workflow so that it can be reproduced."
]:
    add_bullet(item)

# ---------------------------------------------------------
# 2. DATASET OVERVIEW
# ---------------------------------------------------------

add_heading("2. Dataset Overview")

add_paragraph(
    "The project uses the public Sephora Products and Skincare Reviews "
    "dataset. It contains a product catalogue and customer reviews. "
    "Although the project is intended to support skincare recommendations, "
    "the catalogue also includes other beauty categories such as makeup, "
    "haircare, fragrance and beauty devices. This broader catalogue is "
    "treated as a scope limitation when interpreting the results."
)

add_table(
    ["Dataset", "Records", "Columns", "Purpose"],
    [
        ["Product catalogue", "8,494", "27",
         "Product details, categories, prices, ratings and popularity."],
        ["Combined reviews", "1,094,411", "19",
         "Customer feedback, ratings and profile attributes."]
    ]
)

add_paragraph(
    "The review data was supplied in multiple CSV files and was also "
    "combined into a single review file for analysis. The integrated "
    "pipeline processes the combined review file in chunks of 100,000 "
    "records to reduce memory usage."
)

add_heading("2.1 Tools and Libraries", 2)

add_table(
    ["Tool / Library", "Use in the project"],
    [
        ["Python", "Main programming language."],
        ["pandas", "CSV processing, data auditing, cleaning and validation."],
        ["NumPy", "Numerical operations and missing-value handling."],
        ["matplotlib", "Data-quality and preprocessing visualizations."],
        ["pathlib", "Project paths and file management."],
        ["python-docx", "Generation of the internship report."],
        ["VS Code and PowerShell", "Development and execution environment."]
    ]
)

# ---------------------------------------------------------
# 3. INITIAL DATA AUDIT
# ---------------------------------------------------------

add_heading("3. Initial Data Quality Audit")

add_paragraph(
    "The first stage was to inspect the dimensions, column names, "
    "data types, missing values, duplicate records and basic numerical "
    "ranges. The audit was performed before applying the integrated "
    "preprocessing pipeline. Separate audit summaries were saved in "
    "the outputs folder."
)

add_heading("3.1 Missing Values in Product Data", 2)

add_table(
    ["Field", "Missing records", "Missing percentage"],
    [
        ["sale_price_usd", "8,224", "96.82%"],
        ["value_price_usd", "8,043", "94.69%"],
        ["variation_desc", "7,244", "85.28%"],
        ["child_max_price / child_min_price", "5,740 each", "67.58%"],
        ["highlights", "2,207", "25.98%"],
        ["size", "1,631", "19.20%"],
        ["variation_value", "1,598", "18.81%"],
        ["variation_type", "1,444", "17.00%"],
        ["tertiary_category", "990", "11.66%"],
        ["ingredients", "945", "11.13%"],
        ["rating / reviews", "278 each", "3.27%"],
        ["secondary_category", "8", "0.09%"]
    ]
)

add_heading("3.2 Missing Values in Review Data", 2)

add_table(
    ["Field", "Missing records", "Missing percentage"],
    [
        ["helpfulness", "561,592", "51.31%"],
        ["review_title", "310,654", "28.39%"],
        ["hair_color", "226,768", "20.72%"],
        ["eye_color", "209,628", "19.15%"],
        ["skin_tone", "170,539", "15.58%"],
        ["is_recommended", "167,988", "15.35%"],
        ["skin_type", "111,557", "10.19%"],
        ["review_text", "1,444", "0.13%"]
    ]
)

add_paragraph(
    "The missing-value patterns differ by field. Some product attributes "
    "are optional or applicable only to particular product variations. "
    "Similarly, customers may choose not to provide profile information "
    "or helpfulness feedback. Therefore, missing values were not treated "
    "as if they all represented the same problem."
)

add_image(
    "missing_values_comparison.png",
    "Figure 1. Missing-value comparison before and after selected treatments."
)

# ---------------------------------------------------------
# 4. MISSING VALUE TREATMENT
# ---------------------------------------------------------

add_heading("4. Missing-Value Handling")

add_paragraph(
    "A field-specific approach was used instead of filling every "
    "missing value with a mean, median or fixed text. The objective "
    "was to retain useful information while making missingness "
    "visible to later analysis."
)

add_table(
    ["Finding", "Evidence", "Treatment", "Reason"],
    [
        [
            "Missing customer profile categories",
            "Skin type: 111,557; skin tone: 170,539; "
            "eye colour: 209,628; hair colour: 226,768.",
            "Filled missing category values with 'unknown'.",
            "Keeps records available without guessing a customer's profile."
        ],
        [
            "Missing ingredients",
            "945 product records (11.13%).",
            "Preserved missing values and added ingredients_missing.",
            "An absent ingredient list should not be replaced with invented data."
        ],
        [
            "Missing helpfulness feedback",
            "561,592 review records (51.31%).",
            "Preserved null values and added helpfulness_missing.",
            "Missing feedback is not the same as zero helpfulness."
        ],
        [
            "Missing recommendation labels",
            "167,988 review records (15.35%).",
            "Preserved null values and added recommendation_missing.",
            "Avoids incorrectly classifying unknown recommendations as false."
        ],
        [
            "Missing product variation and price attributes",
            "Some fields have substantial missingness.",
            "Preserved original missing values.",
            "These attributes may not apply to every product."
        ],
        [
            "Missing review title or text",
            "310,654 titles and 1,444 review texts missing.",
            "Preserved missing values.",
            "Avoids creating artificial customer-written content."
        ]
    ]
)

add_paragraph(
    "After the integrated pipeline, missing values in skin_type, "
    "skin_tone, eye_color and hair_color were reduced to zero because "
    "the missing entries were represented by the 'unknown' category. "
    "The original null values in helpfulness and is_recommended remained, "
    "with separate indicators recording their missingness."
)

# ---------------------------------------------------------
# 5. DUPLICATE ANALYSIS
# ---------------------------------------------------------

add_heading("5. Duplicate Record Inspection")

add_paragraph(
    "Exact duplicate review records were checked across the complete "
    "1,094,411-row review dataset using row hashes stored in a temporary "
    "SQLite table. The hash values were converted to strings before "
    "storage to avoid SQLite integer-range issues."
)

add_table(
    ["Check", "Result"],
    [
        ["Total review records inspected", "1,094,411"],
        ["Exact duplicate rows detected", "0"],
        ["Unique author-product combinations", "1,088,886"],
        ["Repeated author-product combinations", "4,953"],
        ["Additional reviews within repeated combinations", "5,525"]
    ]
)

add_paragraph(
    "Repeated author-product combinations were not automatically "
    "deleted. The same customer may submit more than one review for "
    "the same product. Without a reliable review identifier and a "
    "more detailed timestamp-based investigation, removing these "
    "records could discard genuine feedback."
)

add_heading("5.1 Inspection of the Unnamed Index Column", 2)

add_paragraph(
    "The review dataset contained an 'Unnamed: 0' column. It had "
    "1,094,411 values, a minimum of 0, a maximum of 602,129 and "
    "602,130 unique values. It was not sequential across the full "
    "dataset and contained 492,281 repeated values. Because it was "
    "not a reliable unique review identifier, the column was removed "
    "from the processed review output. No review rows were deleted "
    "because of this column."
)

add_paragraph(
    "A hash-based duplicate audit is a practical check, although "
    "hash collisions are theoretically possible. The result should "
    "therefore be understood as an operational duplicate check rather "
    "than a mathematical guarantee."
)

# ---------------------------------------------------------
# 6. OUTLIER ANALYSIS
# ---------------------------------------------------------

add_heading("6. Outlier Detection and Treatment")

add_paragraph(
    "Potential outliers were identified in selected product fields "
    "using the Interquartile Range method. The IQR is calculated as "
    "Q3 minus Q1. Values below Q1 - 1.5 × IQR or above Q3 + 1.5 × IQR "
    "are flagged for inspection."
)

add_table(
    ["Field", "Q1", "Q3", "IQR upper limit", "Flagged records"],
    [
        ["price_usd", "25", "58", "107.50", "845 (9.95%)"],
        ["rating", "3.98", "4.53", "5.35", "339 (4.13%)"],
        ["reviews", "26", "418", "1,006", "913 (11.11%)"],
        ["loves_count", "3,758", "26,841.25",
         "61,466.12", "951 (11.20%)"]
    ]
)

add_paragraph(
    "The IQR method identifies unusual values relative to the dataset "
    "distribution. It does not prove that a value is incorrect. For "
    "example, the highest observed product price was $1,900 for a "
    "Shani Darden by Déesse PRO LED Light Mask. Other high-priced "
    "records included beauty devices and premium skincare products."
)

add_paragraph(
    "The flagged prices were therefore preserved rather than removed. "
    "High review counts and loves_count values may represent genuine "
    "product popularity. Valid ratings between 1 and 5 were also "
    "preserved, including low ratings, because negative customer "
    "feedback is important to a recommendation system."
)

add_image(
    "product_price_distribution.png",
    "Figure 3. Product price distribution, including high-priced products."
)

add_image(
    "product_rating_distribution.png",
    "Figure 4. Product rating distribution."
)

# ---------------------------------------------------------
# 7. STANDARDIZATION
# ---------------------------------------------------------

add_heading("7. Data Standardization")

add_paragraph(
    "Standardization was performed to improve consistency across "
    "text fields, category labels, dates and numerical columns."
)

add_heading("7.1 Text and Category Standardization", 2)

for item in [
    "Leading and trailing spaces were removed from relevant text fields.",
    "Product category fields were converted to lowercase.",
    "Review profile categories such as skin_type, skin_tone, eye_color "
    "and hair_color were standardized to lowercase.",
    "The index-like 'Unnamed: 0' column was excluded from the processed reviews.",
    "Product identifiers and author identifiers were read as strings "
    "to avoid inconsistent identifier types."
]:
    add_bullet(item)

add_heading("7.2 Date and Numeric Conversion", 2)

add_paragraph(
    "The review submission_time field was converted to a datetime "
    "representation. Numerical fields such as rating, helpfulness, "
    "price_usd, review counts and feedback counts were converted "
    "using pandas numeric conversion functions. The pipeline recorded "
    "conversion errors for validation."
)

add_paragraph(
    "The integrated pipeline reported zero numeric conversion errors "
    "for the selected product and review fields. The original row "
    "counts were retained."
)

# ---------------------------------------------------------
# 8. NORMALIZATION
# ---------------------------------------------------------

add_heading("8. Numerical Normalization")

add_paragraph(
    "Min-Max normalization was applied to selected product features. "
    "This transformation scales values to a range from 0 to 1."
)

add_paragraph(
    "The formula used was:"
)

formula = doc.add_paragraph()
formula.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = formula.add_run(
    "Normalized value = (x - minimum) / (maximum - minimum)"
)
r.bold = True

add_table(
    ["Feature", "Original minimum", "Original maximum", "Normalized range"],
    [
        ["price_usd", "$3", "$1,900", "0 to 1"],
        ["loves_count", "0", "1,401,068", "0 to 1"],
        ["reviews", "1", "21,281", "0 to 1"],
        ["rating", "1", "5", "0 to 1"]
    ]
)

add_paragraph(
    "The original feature columns were retained, and separate "
    "_normalized columns were created. Missing values in product "
    "reviews and ratings were preserved rather than being assigned "
    "artificial normalized values."
)

add_paragraph(
    "An important limitation is that Min-Max normalization is "
    "sensitive to extreme values. The $1,900 product price can "
    "compress the normalized values of many lower-priced products. "
    "Logarithmic transformation or RobustScaler may be evaluated "
    "in a future modelling stage."
)

add_paragraph(
    "For a predictive model, the scaler should be fitted using only "
    "the training data and then applied to validation and test data. "
    "This avoids data leakage. The normalization in this project "
    "was an exploratory preprocessing step, not a final model-training "
    "scaling procedure."
)

add_image(
    "preprocessing_summary.png",
    "Figure 5. Summary of preprocessing operations."
)

# ---------------------------------------------------------
# 9. INTEGRATED PIPELINE
# ---------------------------------------------------------

add_heading("9. Integrated Preprocessing Pipeline")

add_paragraph(
    "An integrated Python script was developed to combine the main "
    "preprocessing operations into a repeatable workflow. Product "
    "records were processed as a complete catalogue, while reviews "
    "were read in chunks of 100,000 records to manage memory usage."
)

add_heading("9.1 Pipeline Stages", 2)

stages = [
    "Read the raw product and combined review datasets.",
    "Inspect the input structure and expected fields.",
    "Clean text values and standardize category labels.",
    "Remove the non-unique index-like review column.",
    "Handle selected missing profile categories and create missingness flags.",
    "Convert dates and numerical columns into appropriate data types.",
    "Normalize selected numerical product features.",
    "Write processed product and review files.",
    "Validate record counts, expected columns and conversion errors."
]

for stage in stages:
    add_number(stage)

add_image(
    "week3_preprocessing_flowchart.png",
    "Figure 6. End-to-end preprocessing pipeline flowchart.",
    width=5.7
)

add_heading("9.2 Simplified Pseudocode", 2)

pseudocode = (
    "LOAD product catalogue\n"
    "LOAD review dataset in chunks\n\n"
    "FOR each product record:\n"
    "    standardize text and category fields\n"
    "    convert numerical columns\n"
    "    create missing ingredient indicator\n"
    "    normalize selected numerical features\n\n"
    "FOR each review chunk:\n"
    "    remove the index-like column\n"
    "    standardize text and profile categories\n"
    "    replace missing profile categories with 'unknown'\n"
    "    create helpfulness and recommendation missingness flags\n"
    "    convert date and numerical fields\n"
    "    append cleaned records to processed output\n\n"
    "VALIDATE record counts and conversion errors\n"
    "SAVE processed datasets and validation summaries"
)

code_paragraph = doc.add_paragraph()
code_run = code_paragraph.add_run(pseudocode)
code_run.font.name = "Consolas"
code_run.font.size = Pt(9)

# ---------------------------------------------------------
# 10. VALIDATION
# ---------------------------------------------------------

add_heading("10. Pipeline Validation and Results")

add_paragraph(
    "Validation was performed after running the integrated pipeline. "
    "The checks focused on whether the pipeline retained the expected "
    "records, removed the index-like field, applied missing-value "
    "treatments and produced normalized numerical features."
)

add_table(
    ["Validation check", "Observed result"],
    [
        ["Product records", "8,494"],
        ["Review records", "1,094,411"],
        ["Review processing", "11 chunks of up to 100,000 records"],
        ["Product numeric conversion errors", "0"],
        ["Review numeric conversion errors", "0"],
        ["Record count preserved", "Yes"],
        ["Unnamed: 0 in processed reviews", "Not found"],
        ["Missing skin_type after treatment", "0"],
        ["Missing skin_tone after treatment", "0"],
        ["Missing eye_color after treatment", "0"],
        ["Missing hair_color after treatment", "0"],
        ["helpfulness_missing indicator count", "561,592"],
        ["recommendation_missing indicator count", "167,988"],
        ["Normalized feature ranges", "0 to 1"]
    ]
)

add_paragraph(
    "The validation confirmed that all expected review records were "
    "retained and the selected numerical conversions completed without "
    "reported errors. The remaining null values in optional fields "
    "were intentional and were not treated as pipeline failures."
)

# ---------------------------------------------------------
# 11. OUTPUTS AND REPRODUCIBILITY
# ---------------------------------------------------------

add_heading("11. Output Files and Reproducibility")

add_paragraph(
    "The project is organized into separate folders for raw data, "
    "processed data, scripts, outputs, visualizations and documentation. "
    "The raw source files were retained separately from the processed "
    "outputs so that the cleaning steps can be repeated without "
    "overwriting the original data."
)

add_table(
    ["Folder", "Contents"],
    [
        ["data/raw", "Original product and review CSV files."],
        ["data/processed", "Cleaned product and review datasets."],
        ["scripts", "Audit, missing-value, duplicate, outlier, "
         "standardization, normalization and pipeline scripts."],
        ["outputs", "Audit reports, treatment decisions and validation summaries."],
        ["visualizations", "Charts and pipeline flowchart."],
        ["docs", "Week 3 internship report."]
    ]
)

add_heading("11.1 Reproduction Steps", 2)

for item in [
    "Open the Week3_DataCleaning project folder in VS Code.",
    "Ensure Python and the required packages are installed.",
    "Keep the original CSV files in the data/raw folder.",
    "Run the required scripts from the project root directory.",
    "Execute preprocessing_pipeline.py to generate the integrated outputs.",
    "Run the validation scripts and review the generated CSV summaries.",
    "Check the visualizations and report files."
]:
    add_number(item)

add_paragraph(
    "The main Python dependencies used in the project are pandas, "
    "NumPy and matplotlib. The report-generation script additionally "
    "uses python-docx. The project uses relative paths based on the "
    "script location, which makes it easier to run from the project "
    "folder without relying on a fixed absolute directory."
)

# ---------------------------------------------------------
# 12. LIMITATIONS AND FUTURE WORK
# ---------------------------------------------------------

add_heading("12. Limitations and Future Improvements")

add_heading("12.1 Dataset Limitations", 2)

for item in [
    "The product catalogue includes multiple beauty categories, "
    "not only skincare products.",
    "Customer profile information is incomplete and may not represent "
    "all customer groups equally.",
    "Ratings are concentrated toward higher values, which may affect "
    "recommendation evaluation.",
    "The dataset is historical and review dates range from "
    "28 August 2008 to 21 March 2023.",
    "Missing helpfulness and recommendation values cannot safely "
    "be interpreted as negative feedback.",
    "Extreme product prices may be genuine premium products and "
    "should not be removed solely because they exceed an IQR threshold."
]:
    add_bullet(item)

add_heading("12.2 Future Improvements", 2)

add_paragraph(
    "The following improvements are proposed for future project stages. "
    "They were not part of the completed Week 3 data-cleaning pipeline."
)

add_table(
    ["Potential improvement", "Proposed approach", "Value and limitation"],
    [
        [
            "Ingredient enrichment",
            "Explore Open Beauty Facts records for ingredient lists, "
            "product identifiers and brand information. Match using "
            "product name, brand and available barcode identifiers.",
            "Could improve ingredient-based filtering. Coverage and "
            "matching quality may vary."
        ],
        [
            "Consumer interest",
            "Explore Google Trends search-interest data for skincare "
            "terms and product categories over time.",
            "May provide trend context, but relative search interest "
            "is not equivalent to sales or product demand."
        ],
        [
            "Community feedback",
            "Explore permitted Reddit API data for skincare concerns, "
            "ingredient discussions and product experiences.",
            "May reveal user concerns, but content is self-selected "
            "and access is subject to platform terms and availability."
        ],
        [
            "Cosmetic safety signals",
            "Investigate relevant openFDA adverse-event records and "
            "their available product and event fields.",
            "Can support safety-signal exploration, but reports do not "
            "prove that a product caused an adverse event."
        ],
        [
            "India-specific context",
            "Investigate relevant public datasets from data.gov.in "
            "where suitable product, consumer or market fields exist.",
            "Potentially useful for local context, subject to dataset "
            "availability, quality and licensing."
        ]
    ]
)

add_paragraph(
    "Any future external dataset should be assessed for access "
    "conditions, update frequency, field definitions, coverage and "
    "reliability before integration. Product matching should use "
    "multiple identifiers where possible rather than relying only "
    "on approximate product-name similarity."
)

add_heading("12.3 Future Modelling Improvements", 2)

for item in [
    "Evaluate log transformation or RobustScaler for skewed product features.",
    "Fit normalization parameters on training data only.",
    "Assess recommendation quality using suitable ranking metrics.",
    "Compare a popularity baseline with a hybrid recommendation approach.",
    "Measure catalogue coverage and performance for users with limited profile data.",
    "Collect budget and ingredient preferences directly from users rather "
    "than assuming these preferences from incomplete review data."
]:
    add_bullet(item)

# ---------------------------------------------------------
# 13. CONCLUSION
# ---------------------------------------------------------

add_heading("13. Conclusion")

add_paragraph(
    "The Week 3 work established a structured data cleaning and "
    "preprocessing workflow for the Personalized Skincare Product "
    "Recommendation System. The raw product and review datasets "
    "were audited, missing-value patterns were measured, duplicate "
    "records were inspected, potential outliers were reviewed and "
    "data types and text formats were standardized."
)

add_paragraph(
    "The integrated pipeline retained 8,494 product records and "
    "1,094,411 review records. Selected profile fields were assigned "
    "an unknown category where information was missing, while other "
    "missing values were preserved with suitable indicators or left "
    "unchanged when no reliable replacement was available. Potential "
    "outliers were investigated and retained when they appeared to "
    "represent valid products or customer behaviour."
)

add_paragraph(
    "Validation confirmed that the processed datasets retained their "
    "expected record counts and that the selected numerical conversions "
    "completed without reported errors. The resulting files provide "
    "a more consistent foundation for further exploratory analysis "
    "and recommendation modelling. Future work can focus on richer "
    "ingredient information, user preferences, model evaluation and "
    "careful integration of external data sources."
)

# ---------------------------------------------------------
# SAVE REPORT
# ---------------------------------------------------------

doc.save(OUTPUT_FILE)

print("\n" + "=" * 55)
print("WEEK 3 REPORT CREATED SUCCESSFULLY")
print("=" * 55)
print(f"File: {OUTPUT_FILE}")
print(f"Size: {OUTPUT_FILE.stat().st_size:,} bytes")
print("Visualizations folder:", VISUAL_DIR)
print("=" * 55)
