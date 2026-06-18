# =====================================================
# TASK 1 : DATA IMMERSION & WRANGLING
# ApexPlanet Internship
# =====================================================

import pandas as pd
import numpy as np

# =====================================================
# 1. LOAD DATASET
# =====================================================

file_path = "ApexPlanet_DataAnalytics_Dataset.xlsx"

df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx")

print("=" * 60)
print("DATASET LOADED SUCCESSFULLY")
print("=" * 60)

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

# =====================================================
# 2. DATA FAMILIARIZATION
# =====================================================

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
print(df.info())

# =====================================================
# 3. DATA QUALITY ASSESSMENT
# =====================================================

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

print(df.isnull().sum())

print("\n" + "=" * 60)
print("DUPLICATE RECORDS")
print("=" * 60)

duplicate_count = df.duplicated().sum()
print("Duplicate Rows:", duplicate_count)

print("\n" + "=" * 60)
print("SUMMARY STATISTICS")
print("=" * 60)

print(df.describe(include='all'))

# =====================================================
# 4. DATA CLEANING
# =====================================================

print("\n" + "=" * 60)
print("DATA CLEANING")
print("=" * 60)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Handle missing Age values
if "Age" in df.columns:
    df["Age"] = df["Age"].fillna(df["Age"].median())

# Handle missing City values
if "City" in df.columns:
    df["City"] = df["City"].fillna(df["City"].mode()[0])

# =====================================================
# 5. TEXT STANDARDIZATION
# =====================================================

text_columns = [
    col for col in df.columns
    if df[col].dtype == "object"
]

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

if "Gender" in df.columns:
    df["Gender"] = df["Gender"].str.capitalize()

# =====================================================
# 6. DATE STANDARDIZATION
# =====================================================

if "Order_Date" in df.columns:

    df["Order_Date"] = pd.to_datetime(
        df["Order_Date"],
        errors="coerce"
    )

    df["Order_Date"] = df["Order_Date"].dt.strftime(
        "%Y-%m-%d"
    )

# =====================================================
# 7. OUTLIER DETECTION
# =====================================================

print("\n" + "=" * 60)
print("OUTLIER ANALYSIS")
print("=" * 60)

numeric_columns = df.select_dtypes(
    include=np.number
).columns

outlier_summary = []

for col in numeric_columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - (1.5 * IQR)
    upper_bound = Q3 + (1.5 * IQR)

    outliers = df[
        (df[col] < lower_bound) |
        (df[col] > upper_bound)
    ]

    count = len(outliers)

    outlier_summary.append(
        [col, count]
    )

    print(f"{col} : {count} outliers")

outlier_report = pd.DataFrame(
    outlier_summary,
    columns=["Column", "Outlier_Count"]
)

# =====================================================
# 8. FEATURE ENGINEERING
# =====================================================

if "Age" in df.columns:

    def age_group(age):

        if age < 25:
            return "Young"

        elif age < 40:
            return "Adult"

        elif age < 60:
            return "Middle Age"

        else:
            return "Senior"

    df["Customer_Age_Group"] = df["Age"].apply(
        age_group
    )

# =====================================================
# 9. VERIFY SALES CALCULATIONS
# =====================================================

if (
    "Quantity" in df.columns and
    "Unit_Price" in df.columns and
    "Total_Sales" in df.columns
):

    df["Calculated_Total"] = (
        df["Quantity"] *
        df["Unit_Price"]
    )

    mismatch_rows = df[
        ~np.isclose(
            df["Calculated_Total"],
            df["Total_Sales"]
        )
    ]

    print("\nSales Calculation Mismatches:")
    print(len(mismatch_rows))

    df.drop(
        columns=["Calculated_Total"],
        inplace=True
    )

# =====================================================
# 10. DATA DICTIONARY
# =====================================================

descriptions = {
    "Order_ID": "Unique order identifier",
    "Order_Date": "Date when order was placed",
    "Customer_ID": "Unique customer identifier",
    "Customer_Name": "Customer name",
    "Age": "Customer age",
    "Gender": "Customer gender",
    "City": "Customer city",
    "Product": "Purchased product",
    "Category": "Product category",
    "Quantity": "Number of units purchased",
    "Unit_Price": "Price per unit",
    "Total_Sales": "Total transaction amount",
    "Customer_Age_Group": "Derived customer age group"
}

data_dictionary = pd.DataFrame({
    "Column_Name": df.columns,
    "Data_Type": [str(dtype) for dtype in df.dtypes],
    "Description": [
        descriptions.get(col, "Business data field")
        for col in df.columns
    ]
})

data_dictionary.to_excel(
    "Data_Dictionary.xlsx",
    index=False
)

# =====================================================
# 11. DATA QUALITY REPORT
# =====================================================

quality_report = pd.DataFrame({

    "Column_Name": df.columns,

    "Data_Type":
    [str(dtype) for dtype in df.dtypes],

    "Missing_Values":
    df.isnull().sum().values,

    "Unique_Values":
    df.nunique().values

})

quality_report.to_excel(
    "Data_Quality_Report.xlsx",
    index=False
)

# =====================================================
# 12. SAVE CLEAN DATASET
# =====================================================

df.to_excel(
    "Cleaned_Sales_Dataset.xlsx",
    index=False
)

outlier_report.to_excel(
    "Outlier_Report.xlsx",
    index=False
)

# =====================================================
# 13. FINAL VALIDATION
# =====================================================

print("\n" + "=" * 60)
print("FINAL VALIDATION")
print("=" * 60)

print("Final Shape:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nFiles Generated Successfully:")
print("1. Cleaned_Sales_Dataset.xlsx")
print("2. Data_Dictionary.xlsx")
print("3. Data_Quality_Report.xlsx")
print("4. Outlier_Report.xlsx")

print("\nTASK 1 COMPLETED SUCCESSFULLY")