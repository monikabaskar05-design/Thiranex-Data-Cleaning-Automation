import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import re
from datetime import datetime

# Create output folders
os.makedirs("Cleaned_Data", exist_ok=True)
os.makedirs("Reports", exist_ok=True)

# Load Original Dataset
df = pd.read_excel("Dataset/sales_data_raw.xlsx")

print("\nDATA CLEANING AND REPORTING AUTOMATION")
print("=" * 55)

# Initial Dataset Information
original_rows = len(df)
original_columns = len(df.columns)

print("\nORIGINAL DATASET")
print("Total Rows:", original_rows)
print("Total Columns:", original_columns)
print("Duplicate Records:", df.duplicated().sum())
print("Missing Values:", df.isnull().sum().sum())

# STEP 1: Fix Split Amount Records
for index in df.index:
    amount = str(df.loc[index, "Amount"]).strip()
    product_value = str(df.loc[index, "Product"]).strip()

    if amount == "$1" and product_value.isdigit():
        df.loc[index, "Amount"] = "$1," + product_value
        df.loc[index, "Product"] = df.loc[index, "Region"]
        df.loc[index, "Region"] = df.loc[index, "Column1"]

print("\nSplit amount records corrected.")

# STEP 2: Remove Duplicate Records
duplicates_removed = df.duplicated().sum()
df = df.drop_duplicates().copy()

print("Duplicate Records Removed:", duplicates_removed)

# STEP 3: Remove Unnecessary Column
if "Column1" in df.columns:
    df.drop(columns=["Column1"], inplace=True)

# STEP 4: Clean SalesPerson Names
df["SalesPerson"] = (
    df["SalesPerson"]
    .fillna("Unknown")
    .astype(str)
    .str.strip()
    .str.title()
)

# STEP 5: Standardize Region Names
df["Region"] = (
    df["Region"]
    .astype(str)
    .str.strip()
    .str.title()
)

# STEP 6: Standardize Product Names
df["Product"] = (
    df["Product"]
    .astype(str)
    .str.strip()
    .str.title()
)

# STEP 7: Clean Amount Column
df["Amount"] = (
    df["Amount"]
    .astype(str)
    .str.replace(r"[$,]", "", regex=True)
)

df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

# STEP 8: Handle Missing Amount Values
missing_amounts = df["Amount"].isnull().sum()

df["Amount"] = df.groupby("Product")["Amount"].transform(
    lambda x: x.fillna(x.median())
)

df["Amount"] = df["Amount"].fillna(df["Amount"].median())

print("Missing Amounts Handled:", missing_amounts)

# STEP 9: Standardize Date Formats
def clean_date(value):
    value = str(value).strip()

    formats = [
        "%Y-%m-%d",
        "%m/%d/%Y",
        "%d-%m-%Y",
        "%Y/%m/%d",
        "%d-%b-%Y",
        "%d/%m/%Y",
        "%Y%m%d",
        "%d/%m/%y",
        "%Y-%b-%d"
    ]

    # Resolve ambiguous date using surrounding dataset sequence
    if value == "11/1/2023":
        return pd.Timestamp("2023-01-11")

    for fmt in formats:
        try:
            return pd.Timestamp(datetime.strptime(value, fmt))
        except ValueError:
            continue

    return pd.NaT


df["Date"] = df["Date"].apply(clean_date)

# Handle invalid dates
invalid_dates = df["Date"].isnull().sum()

if invalid_dates > 0:
    df = df.dropna(subset=["Date"])

# STEP 10: Sort Cleaned Dataset
df = df.sort_values("Date").reset_index(drop=True)

# STEP 11: Save Cleaned Dataset
df.to_excel(
    "Cleaned_Data/cleaned_sales_data.xlsx",
    index=False
)

df.to_csv(
    "Cleaned_Data/cleaned_sales_data.csv",
    index=False
)

# STEP 12: Generate Data Quality Report
cleaned_rows = len(df)

quality_report = pd.DataFrame({
    "Metric": [
        "Original Rows",
        "Original Columns",
        "Duplicate Records Removed",
        "Missing Amounts Handled",
        "Invalid Dates Removed",
        "Final Cleaned Rows",
        "Final Cleaned Columns",
        "Remaining Missing Values",
        "Remaining Duplicate Records"
    ],
    "Value": [
        original_rows,
        original_columns,
        duplicates_removed,
        missing_amounts,
        invalid_dates,
        cleaned_rows,
        len(df.columns),
        df.isnull().sum().sum(),
        df.duplicated().sum()
    ]
})

quality_report.to_excel(
    "Reports/data_quality_report.xlsx",
    index=False
)

quality_report.to_csv(
    "Reports/data_quality_report.csv",
    index=False
)

# STEP 13: Generate Summary Report
summary = df.groupby("Product").agg(
    Total_Sales=("Amount", "sum"),
    Total_Orders=("OrderID", "count"),
    Average_Sales=("Amount", "mean")
).reset_index()

summary.to_excel(
    "Reports/sales_summary_report.xlsx",
    index=False
)

# STEP 14: Generate Visualizations

# Missing Values Comparison
plt.figure(figsize=(9, 5))

missing_comparison = [
    df.isnull().sum().sum(),
    df.duplicated().sum()
]

sns.barplot(
    x=["Missing Values", "Duplicate Records"],
    y=missing_comparison
)

plt.title("Data Quality Issues After Cleaning")
plt.ylabel("Count")
plt.tight_layout()

plt.savefig("Reports/data_quality_check.png")
plt.close()

# Product-wise Sales
plt.figure(figsize=(9, 5))

sns.barplot(
    data=summary,
    x="Product",
    y="Total_Sales"
)

plt.title("Product-wise Sales Summary")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("Reports/product_sales_summary.png")
plt.close()

# STEP 15: Final Results
print("\nFINAL DATA CLEANING SUMMARY")
print("=" * 55)

print("Original Records:", original_rows)
print("Cleaned Records:", cleaned_rows)
print("Duplicates Removed:", duplicates_removed)
print("Missing Amounts Handled:", missing_amounts)
print("Invalid Dates Removed:", invalid_dates)
print("Remaining Missing Values:", df.isnull().sum().sum())

print("\nGenerated Files:")
print("1. Cleaned_Data/cleaned_sales_data.xlsx")
print("2. Cleaned_Data/cleaned_sales_data.csv")
print("3. Reports/data_quality_report.xlsx")
print("4. Reports/data_quality_report.csv")
print("5. Reports/sales_summary_report.xlsx")
print("6. Reports/data_quality_check.png")
print("7. Reports/product_sales_summary.png")

print("\nDATA CLEANING AND REPORTING COMPLETED SUCCESSFULLY!")