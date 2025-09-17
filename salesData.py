import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Handle file reading errors
try:
    df = pd.read_csv('sales_data.csv')
    print(df.head())
except FileNotFoundError:
    print("Error: 'sales_data.csv' not found. Please check the file path.")
    exit()
except pd.errors.EmptyDataError:
    print("Error: 'sales_data.csv' is empty.")
    exit()
except pd.errors.ParserError:
    print("Error: 'sales_data.csv' is corrupted or has parsing issues.")
    exit()

# Check for data types
print(df.dtypes)

# Check for missing values
df_missing = df.isna()
print(df_missing.isnull())

# Drop rows with missing values
df = df.dropna()

# Numerical stats like mean standard deviation min max etc
numerical_stats = df.describe()
print(numerical_stats)

# Calculates the mean by group
# The average revenue for mouse is 7250, for keyboard is 4375, and for laptop is 5000.
df_meanrevenuebyproduct = df.groupby('Product')['Revenue'].mean()
print(df_meanrevenuebyproduct)


# Set seaborn style
sns.set(style="whitegrid", palette="muted")

# Bar Chart: Total Revenue by Product
plt.figure(figsize=(8, 5))
product_revenue = df.groupby('Product')['Revenue'].sum().reset_index()
sns.barplot(data=product_revenue, x='Product', y='Revenue', palette="Blues_d")
plt.xlabel('Product')
plt.ylabel('Total Revenue')
plt.title('Total Revenue by Product')
plt.tight_layout()
plt.show()

# Line Chart: Total Revenue by Date
plt.figure(figsize=(10, 5))
date_revenue = df.groupby('Date')['Revenue'].sum().reset_index()
sns.lineplot(data=date_revenue, x='Date', y='Revenue', marker="o", color="teal")
plt.xlabel('Date')
plt.ylabel('Total Revenue')
plt.title('Total Revenue by Date')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Scatter Plot: Revenue by Date
plt.figure(figsize=(10, 5))
sns.scatterplot(data=date_revenue, x='Date', y='Revenue', s=80, color="orange", edgecolor="black")
plt.xlabel('Date')
plt.ylabel('Revenue')
plt.title('Revenue by Date (Scatter Plot)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Histogram: Distribution of Revenue
plt.figure(figsize=(8, 5))
sns.histplot(df['Revenue'], bins=10, kde=True, color="skyblue", edgecolor="black")
plt.xlabel('Revenue')
plt.ylabel('Frequency')
plt.title('Distribution of Revenue')
plt.tight_layout()
plt.show()