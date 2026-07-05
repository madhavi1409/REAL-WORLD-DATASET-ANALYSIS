import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Sample.csv", encoding="latin1")

print("Dataset Loaded Successfully\n")


print("First 5 Rows")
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


print("\nDuplicate Records")
print(df.duplicated().sum())


df.drop_duplicates(inplace=True)

print("\nDataset Shape After Cleaning")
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

product_sales = df.groupby("Sub-Category")["Revenue"].sum().sort_values(ascending=False)
print("\nTop Selling Products")
print(product_sales)


category_sales = df.groupby("Category")["Revenue"].sum()
print("\nCategory Revenue")
print(category_sales)


city_sales = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)
print("\nTop Cities")
print(city_sales)


monthly_sales = df.groupby("Month")["Revenue"].sum()
print("\nMonthly Revenue")
print(monthly_sales)


plt.figure(figsize=(8,5))
sns.barplot(data=df, x="Category", y="Revenue", estimator=sum)
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.savefig("revenue_by_category.png")
plt.show()


plt.figure(figsize=(12,5))
city_sales.head(10).plot(kind="bar")
plt.title("Top 10 Cities by Revenue")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.savefig("top_10_cities.png")
plt.show()


month_order = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

monthly_sales = monthly_sales.reindex(month_order)

plt.figure(figsize=(10,5))
monthly_sales.plot(marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.savefig("monthly_revenue.png")
plt.show()

plt.figure(figsize=(8,5))
sns.histplot(df["Revenue"], bins=30)
plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.savefig("revenue_distribution.png")
plt.show()


numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(8,5))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nAnalysis Completed Successfully")
print("\nAll charts saved successfully as PNG images.")