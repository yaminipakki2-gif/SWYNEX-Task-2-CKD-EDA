# SWYNEX Task 2 – CKD Exploratory Data Analysis

## 1. Project Overview
This project performs Exploratory Data Analysis (EDA) on a cleaned Chronic Kidney Disease (CKD) dataset using Python, Pandas and Matplotlib.

The objective is to understand the dataset, examine missing values, compare numerical attributes across CKD and non-CKD groups, and generate meaningful visualisations.

## 2. Dataset Overview
- Total records: 400
- Total attributes: 25
- CKD-labelled records: 250 (62.5%)
- Not-CKD-labelled records: 150 (37.5%)
- Exact duplicate rows: 0
- Missing cells: 1,012

## 3. Tools and Libraries
- Python 3
- Pandas
- Matplotlib

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

## 4. How to Run the Project

Keep these files in the same folder:
- `eda_analysis.py`
- `ckd_cleaned.csv`
- `requirements.txt`

Run:

```bash
py eda_analysis.py
```

The script automatically generates an `outputs` folder containing charts, CSV summaries and an insights report.

## 5. Analysis Performed
1. Dataset loading and inspection.
2. Column-name standardisation.
3. Numeric and categorical data type conversion.
4. Duplicate record checking.
5. Missing-value analysis.
6. Descriptive statistical analysis.
7. CKD class distribution analysis.
8. Numerical comparisons by class.
9. Categorical cross-tabulations.
10. Correlation analysis and visualisation.

Missing values are reported and considered during interpretation. No blanket imputation or automatic deletion of incomplete records is performed.

## 6. Key Findings

- 400 records: 250 CKD (62.5%) and 150 not-CKD (37.5%).
- Mean serum creatinine: CKD 4.41; not-CKD 0.87.
- Mean blood urea: CKD 72.39; not-CKD 32.80.
- Mean haemoglobin: CKD 10.65; not-CKD 15.19.
- Mean random blood glucose: CKD 175.42; not-CKD 107.72.
- Hypertension marked yes in 147 of 250 CKD-labelled records (58.8%).
- Total missing cells: 1,012.

These findings describe patterns in the dataset and do not establish causation.

## 7. Visualisations
The project generates six charts:

1. CKD class distribution.
2. Missing values by attribute.
3. Serum creatinine by class.
4. Haemoglobin by class.
5. Blood urea by class.
6. Numerical correlation heatmap.

## 8. Generated Reports
- `column_profile.csv`
- `missing_value_summary.csv`
- `descriptive_statistics.csv`
- `class_distribution.csv`
- `numeric_summary_by_class.csv`
- Categorical comparison CSV files.
- `numeric_correlation_matrix.csv`
- `eda_insights.txt`

## 9. Disclaimer
This project is intended for educational and exploratory data analysis purposes only. It is not a clinical diagnostic tool and must not be used for medical decisions.
