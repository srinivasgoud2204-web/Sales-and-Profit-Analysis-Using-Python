#---------------------------------------------------------------------------------------
# Name:        module1
# Purpose:
#
# Author:      admin
#
# Created:     11-12-2026
# Copyright:   (c) admin 2026
# Licence:     <your licence>
#---------------------------------------------------------------------------------------

def main():
    pass

if __name__ == '__main__':
    main()
import pandas as pd

df = pd.read_csv(r"C:\Users\admin\OneDrive\Desktop\data.csv")

print(df)
print(df.head())
print(df.info())
print(df.isnull().sum())
# Sales Statistics
print("\n--- SALES STATISTICS ---")

print("Average Sales:", df["Sales"].mean())
print("Total Sales:", df["Sales"].sum())
print("Highest Sale:", df["Sales"].max())
print("Lowest Sale:", df["Sales"].min())
category_sales = df.groupby("Category")["Sales"].sum()
print("Top Selling Category:", category_sales.idxmax())
import matplotlib.pyplot as plt

# Calculate total sales by category
category_sales = df.groupby("Category")["Sales"].sum()

# Create bar chart
plt.figure(figsize=(8, 5))

category_sales.plot(
    kind="bar",
    color="skyblue"
)

plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()
# Pie Chart
plt.figure(figsize=(7, 7))

category_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by Category")
plt.ylabel("")

plt.tight_layout()
plt.show()
# Check duplicate records
print("Duplicate Records:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df = df.dropna()

print("Cleaned Dataset:")
print(df)
# PROFIT ANALYSIS

print("\n--- PROFIT ANALYSIS ---")

print("Total Profit:", df["Profit"].sum())
print("Average Profit:", df["Profit"].mean())
print("Highest Profit:", df["Profit"].max())
print("Lowest Profit:", df["Profit"].min())

# Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()

print("\nProfit by Category:")
print(category_profit)
# PROFIT BAR CHART

plt.figure(figsize=(8, 5))

category_profit.plot(
    kind="bar",
    color="lightgreen"
)

plt.title("Total Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()
# SALES VS PROFIT COMPARISON

comparison = df.groupby("Category")[["Sales", "Profit"]].sum()

comparison.plot(
    kind="bar",
    figsize=(9, 5),
    color=["skyblue", "lightgreen"]
)

plt.title("Sales vs Profit by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.legend(["Sales", "Profit"])

plt.tight_layout()
plt.show()
# BUSINESS INSIGHTS

print("\n========== BUSINESS INSIGHTS ==========")

print("1. Electronics generates the highest sales:",
      category_sales.idxmax())

print("2. Electronics generates the highest profit:",
      category_profit.idxmax())

print("3. Total Revenue:", df["Sales"].sum())

print("4. Total Profit:", df["Profit"].sum())

profit_percentage = (df["Profit"].sum() / df["Sales"].sum()) * 100

print("5. Overall Profit Margin:", round(profit_percentage, 2), "%")

print("=======================================")
