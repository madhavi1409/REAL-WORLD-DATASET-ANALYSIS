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

print("\nDataset Info")
print(df.info())

print("\nStatistical Summary")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

df.dropna(inplace=True)

print("\nDuplicate Rows")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

print("\nShape After Cleaning")
print(df.shape)

df["Revenue"] = df["Sales"]

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.month_name()

print("\nTotal Revenue")
print(df["Revenue"].sum())

print("\nAverage Revenue")
print(df["Revenue"].mean())

print("\nHighest Revenue")
print(df["Revenue"].max())

print("\nLowest Revenue")
print(df["Revenue"].min())

product_sales = df.groupby("Product Name")["Revenue"].sum().sort_values(ascending=False)
print("\nProduct-wise Sales")
print(product_sales)

category_revenue = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
print("\nCategory-wise Revenue")
print(category_revenue)

city_revenue = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)
print("\nCity-wise Revenue")
print(city_revenue)

monthly_revenue = df.groupby("Month")["Revenue"].sum()

print("\nMonthly Revenue")
print(monthly_revenue)

# ---------------- Top 10 Products ----------------
plt.figure(figsize=(12,6))
product_sales.head(10).plot(kind="bar")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.savefig("top_10_products.png")
plt.show()

# ---------------- Category-wise Revenue ----------------
plt.figure(figsize=(6,5))
sns.barplot(data=df, x="Category", y="Revenue", estimator=sum)
plt.title("Category-wise Revenue")
plt.savefig("category_revenue.png")
plt.show()

# ---------------- Top 10 Cities ----------------
plt.figure(figsize=(10,5))
city_revenue.head(10).plot(kind="bar")
plt.title("Top 10 Cities by Revenue")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.savefig("top_10_cities.png")
plt.show()

# ---------------- Monthly Revenue ----------------
month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly_revenue = monthly_revenue.reindex(month_order)

plt.figure(figsize=(10,5))
monthly_revenue.plot(marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.savefig("monthly_revenue.png")
plt.show()

# ---------------- Correlation Heatmap ----------------
numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(8,5))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nTop 10 Products")
print(product_sales.head(10))

print("\nTop 10 Cities")
print(city_revenue.head(10))

print("\nAnalysis Completed Successfully")
print("All charts saved successfully as PNG images.")