
import pandas as pd
import numpy as np

# 1. Create Sales DataFrame with missing values and duplicates
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115, 103, 108],
    "Date": ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04",
             "2026-12-05", "2026-12-06", "2026-12-07", "2026-12-08",
             "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-12",
             "2026-12-13", "2026-12-14", "2026-12-15", "2026-12-03",
             "2026-12-08"],
    "Region": ["North", "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East", "West",
               np.nan, "South", "North", "East", "West"],
    "Category": ["Electronics", "Clothing", "Furniture", "Electronics",
                 "Clothing", "Furniture", "Electronics", np.nan,
                 "Furniture", "Clothing", "Electronics", "Furniture",
                 "Clothing", "Electronics", "Furniture",
                 "Furniture", np.nan],
    "Product": ["Laptop", "Shirt", "Chair", "Mobile", "Jeans",
                "Table", "Headphone", "Sofa", "Bed", "Jacket",
                "Tablet", "Desk", "T-shirt", "Camera", "Cupboard",
                "Headphone", "Sofa"],
    "Units_Sold": [2, 5, 3, np.nan, 4, 2, 6, 1, 3, 5,
                   2, np.nan, 4, 3, 1, 6, 1],
    "Unit_Price": [50000, 800, 4000, 30000, np.nan, 7000,
                   1500, 25000, 12000, 2000, 25000, 5000,
                   600, 18000, 10000, 1500, 25000]
}

df = pd.DataFrame(data)

print("===== ORIGINAL DATAFRAME =====")
print(df)

# 2. Remove duplicate rows
df = df.drop_duplicates()

print("\n===== AFTER REMOVING DUPLICATES =====")
print(df)

# 3. Handle missing values
# Fill numerical columns with median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill categorical columns with mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

print("\n===== CLEANED DATAFRAME =====")
print(df)

# 4. Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# 5. Calculate Total_Sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

# Series arithmetic aligns values by index
df["Total_Sales"] = units * price

print("\n===== SALES DATA WITH TOTAL SALES =====")
print(df)

# 6. Demonstrate loc indexing
print("\n===== LOC: SELECT NORTH REGION =====")
print(df.loc[df["Region"] == "North"])

# Select specific columns using loc
print("\n===== LOC: SELECT PRODUCT AND TOTAL SALES =====")
print(df.loc[:, ["Product", "Total_Sales"]])

# 7. Demonstrate iloc indexing
print("\n===== ILOC: FIRST 5 ROWS =====")
print(df.iloc[0:5])

print("\n===== ILOC: FIRST 3 ROWS AND 4 COLUMNS =====")
print(df.iloc[0:3, 0:4])

# 8. Group sales by Region
region_summary = df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Units=("Units_Sold", "mean"),
    Order_Count=("Order_ID", "count"),
    Total_Revenue=("Total_Sales", "sum"),
    Average_Revenue=("Total_Sales", "mean")
)

print("\n===== REGION-WISE SALES SUMMARY =====")
print(region_summary)

# 9. Group sales by Category
category_summary = df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Units=("Units_Sold", "mean"),
    Order_Count=("Order_ID", "count"),
    Total_Revenue=("Total_Sales", "sum"),
    Average_Revenue=("Total_Sales", "mean")
)

print("\n===== CATEGORY-WISE SALES SUMMARY =====")
print(category_summary)

# 10. Descriptive statistics
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

# 11. Filter high-value sales
print("\n===== SALES ABOVE 50000 =====")
print(df.loc[df["Total_Sales"] > 50000])

# 12. Check remaining missing values
print("\n===== MISSING VALUE COUNT =====")
print(df.isnull().sum())

print("\nSales Data Cleaning and Aggregation Completed!")
