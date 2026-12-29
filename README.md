# Data Cleaning & Reporting Automation

## Project Overview
This project automates data cleaning and reporting using Python. It identifies and handles missing values, duplicate records, inconsistent formats, and incorrect data entries. It also generates automated reports and visual summaries.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL
- Excel

## Project Structure
```text
Thiranex_Data_Cleaning_Automation/
│
├── Dataset/
│   └── sales_data_raw.xlsx
│
├── Cleaned_Data/
│   ├── cleaned_sales_data.xlsx
│   └── cleaned_sales_data.csv
│
├── Reports/
│   ├── data_quality_report.xlsx
│   ├── data_quality_report.csv
│   ├── sales_summary_report.xlsx
│   ├── data_quality_check.png
│   └── product_sales_summary.png
│
├── data_cleaning.py
├── README.md
└── requirements.txt
```

## Data Cleaning Operations
- Identified and removed duplicate records.
- Handled missing salesperson names.
- Imputed missing sales amounts using product-wise median values.
- Standardized salesperson, product, and region names.
- Corrected inconsistent date formats.
- Reconstructed incorrectly split sales amount records.
- Removed unnecessary columns.
- Exported cleaned data into Excel and CSV formats.

## Results

| Metric | Result |
|---|---:|
| Original Records | 36 |
| Original Columns | 7 |
| Duplicate Records Removed | 2 |
| Missing Amounts Handled | 4 |
| Invalid Dates Removed | 0 |
| Final Cleaned Records | 34 |
| Final Columns | 6 |
| Remaining Missing Values | 0 |

## Automated Reports
The project generates:
- Data Quality Report
- Product-wise Sales Summary
- Data Quality Visualization
- Product Sales Visualization

## How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Python script:

```bash
python data_cleaning.py
```

## Conclusion
Successfully automated the data cleaning and reporting workflow, producing a structured, cleaned dataset and useful reports for further analysis.