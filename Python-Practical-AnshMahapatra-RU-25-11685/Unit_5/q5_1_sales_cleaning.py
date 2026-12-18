# Name: Ansh Mahapatra
# Roll Number: RU-25-11685
# Unit: 5
# Question Number: 5.1

# End-to-End Sales Data Cleaning & Aggregation
import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))

df = pd.DataFrame({
    "Order_ID": range(1001, 1016),
    "Date": pd.date_range("2026-11-01", periods=15, freq="2D").strftime("%Y-%m-%d"),
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West", "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery"],
    "Product": ["Laptop", "Jeans", "Rice", "Phone", "Shirt", "Oil", "Tablet", "Jacket", "Wheat", "Earbuds", "Saree", "Sugar", "Monitor", "Kurta", "Tea"],
    "Units_Sold": [2, 5, 50, 3, 10, 30, 4, 6, 40, 12, 8, 25, 3, 9, 35],
    "Unit_Price": [55000, 1800, 60, 25000, 900, 150, 30000, 3200, 45, 1500, 2500, 48, 14000, 1100, 220],
})
df = df.astype({"Units_Sold": float, "Unit_Price": float})

# intentional missing values
df.loc[2, "Units_Sold"] = np.nan
df.loc[6, "Unit_Price"] = np.nan
df.loc[9, "Region"] = np.nan
df.loc[12, "Category"] = np.nan
df.loc[4, "Units_Sold"] = np.nan

# 2 intentional duplicate rows
df = pd.concat([df, df.iloc[[1]], df.iloc[[7]]], ignore_index=True)
print("Raw shape:", df.shape, "| Missing values:\n", df.isna().sum(), "\n")

# ---- cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
print("After removing duplicates:", df.shape)
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])
print("Missing values after imputation:", int(df.isna().sum().sum()), "\n")

# ---- Series arithmetic with index alignment ----
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total = units * price                      # aligned on Order_ID index
df["Total_Sales"] = df["Order_ID"].map(total)

# ---- loc / iloc ----
print("loc  -> Rows with Total_Sales > 100000:")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]], "\n")
print("iloc -> First 3 rows, first 5 columns:")
print(df.iloc[:3, :5], "\n")

# ---- groupby + agg ----
for key in ["Region", "Category"]:
    print(f"Summary by {key}:")
    print(df.groupby(key)["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")

print("describe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv(os.path.join(BASE, "cleaned_sales.csv"), index=False)
