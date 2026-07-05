import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Sample.csv", encoding="latin1")

print("Dataset Loaded Successfully")

print("\nFirst 5 Rows")
print(df.head())

print("\nLast 5 Rows")
print(df.tail())

print("\nShape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nDataset Information")
print(df.info())

print("\nStatistical Summary")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

df.dropna(inplace=True)

print("\nDuplicate Values")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

print("\nDataset Shape After Cleaning")
print(df.shape)

df["Revenue"] = df["Sales"]

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.month_name()

print("\nTotal Revenue :", df["Revenue"].sum())
print("Average Revenue :", df["Revenue"].mean())
print("Highest Revenue :", df["Revenue"].max())
print("Lowest Revenue :", df["Revenue"].min())

product_sales = df.groupby("Product Name")["Revenue"].sum().sort_values(ascending=False)
print("\nProduct-wise Sales")
print(product_sales)

category_revenue = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
print("\nCategory-wise Revenue")
print(category_revenue)

city_revenue = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)
print("\nCity-wise Revenue")
print(city_revenue)

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly_revenue = df.groupby("Month")["Revenue"].sum()
monthly_revenue = monthly_revenue.reindex(month_order)

print("\nMonthly Revenue")
print(monthly_revenue)


plt.figure(figsize=(8,5))
category_revenue.plot(kind="bar")
plt.title("Category-wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=0)
plt.savefig("category_revenue.png")
plt.show()


plt.figure(figsize=(10,5))
monthly_revenue.plot(marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.savefig("monthly_revenue.png")
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df["Revenue"], bins=30)
plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.savefig("revenue_distribution.png")
plt.show()


plt.figure(figsize=(8,5))
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.savefig("sales_vs_profit.png")
plt.show()


numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(8,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nAll charts saved successfully as PNG images.")