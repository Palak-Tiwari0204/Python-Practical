# Name     : <Your Name>
# Roll No  : <Your Roll No>
# Unit     : 5
# Question : 5.1
"""End-to-End Sales Data Cleaning & Aggregation with Pandas."""
import os

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

# ---------- 1. Raw data: 16 orders + 2 duplicate rows, with NaN values ----------
data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1016],
    "Date": ["2026-01-05", "2026-01-09", "2026-01-14", "2026-01-20", "2026-02-02",
             "2026-02-08", "2026-02-15", "2026-02-21", "2026-03-03", "2026-03-10",
             "2026-03-17", "2026-03-22", "2026-04-01", "2026-04-09", "2026-04-16",
             "2026-04-23"],
    "Region": ["North", "South", np.nan, "East", "West", "North", "South", "East",
               "North", np.nan, "West", "South", "East", "North", "West", "South"],
    "Category": ["Electronics", "Furniture", "Electronics", "Clothing", "Furniture",
                 "Clothing", "Electronics", "Furniture", "Clothing", "Electronics",
                 "Clothing", "Furniture", "Electronics", "Furniture", "Clothing",
                 "Electronics"],
    "Product": ["Laptop", "Desk", "Phone", "Jacket", "Chair", "Jeans", "Tablet",
                "Bookshelf", "T-Shirt", "Headphones", "Dress", "Sofa", "Monitor",
                "Cabinet", "Sweater", "Camera"],
    "Units_Sold": [5, 3, np.nan, 12, 8, 20, 6, np.nan, 25, 15, 10, 2, 7, 4, 14, 3],
    "Unit_Price": [55000, 9000, 30000, 3500, np.nan, 2200, 28000, 7500, 800, 3200,
                   2800, 42000, 12000, 15000, 1800, np.nan],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[2, 6]]], ignore_index=True)     # 2 duplicate rows
df["Date"] = pd.to_datetime(df["Date"])

print("RAW DATA SHAPE :", df.shape)
print("Duplicate rows :", df.duplicated().sum())
print("Missing values per column:\n", df.isna().sum(), "\n")

# ---------- 2. Cleaning ----------
df = df.drop_duplicates()
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
print("CLEANED SHAPE  :", df.shape)
print("Missing values after cleaning:", int(df.isna().sum().sum()), "\n")

# ---------- 3. Total_Sales using Series arithmetic with index alignment ----------
df = df.set_index("Order_ID")
units = df["Units_Sold"]
price = df["Unit_Price"].sort_index(ascending=False)    # different order on purpose
df["Total_Sales"] = units * price                       # aligned by Order_ID, not by position
print(df, "\n")

# ---------- 4. loc / iloc filtering ----------
print("Orders in the North region with Total_Sales > 50,000 (loc):")
print(df.loc[(df["Region"] == "North") & (df["Total_Sales"] > 50000),
             ["Product", "Units_Sold", "Total_Sales"]], "\n")
print("First 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4], "\n")
print("Orders 1004 to 1008, Product and Total_Sales (loc slice):")
print(df.loc[1004:1008, ["Product", "Total_Sales"]], "\n")

# ---------- 5. Grouped summaries ----------
print("Sales summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Sales summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")

print("describe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv(os.path.join(BASE, "sales_cleaned.csv"))
print("\nSaved sales_cleaned.csv")
