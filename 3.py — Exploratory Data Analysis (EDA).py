# 3. Exploratory Data Analysis (EDA)

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\riyas\OneDrive\Desktop\Demand Forecasting & Inventory Optimization\Dataset\Demand_Forecasting_Inventory_Cleaned.csv")

# Convert Date
df['Date'] = pd.to_datetime(df['Date'])

# 1. Overall Business Summary
print("Total Units Sold:", df['Units_Sold'].sum())
print("Average Daily Demand:", df['Units_Sold'].mean())
print("Total Products:", df['Product_ID'].nunique())
print("Total Stores:", df['Store_ID'].nunique())

# 2. Category-wise Demand
print("\nCategory-wise Demand:")
print(df.groupby('Category')['Units_Sold'].sum().sort_values(ascending=False))

# 3. Top 10 Products
print("\nTop 10 Products:")
print(df.groupby('Product_Name')['Units_Sold'].sum().sort_values(ascending=False).head(10))

# 4. Monthly Demand
df['Month'] = df['Date'].dt.month
monthly_demand = df.groupby('Month')['Units_Sold'].sum()

print("\nMonthly Demand:")
print(monthly_demand)

# 5. Inventory Analysis
print("\nAverage Inventory:", df['Inventory_Level'].mean())
print("Total Units Ordered:", df['Units_Ordered'].sum())

# 6. Demand Visualization
monthly_demand.plot(kind='line', marker='o', figsize=(10, 5))
plt.title("Monthly Demand Trend")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.xticks(range(1, 13))
plt.grid(True)
plt.show()

# 7. Category Visualization
df.groupby('Category')['Units_Sold'].sum().sort_values().plot(
    kind='bar', figsize=(10, 5), color='purple'
)

plt.title("Category-wise Demand")
plt.xlabel("Category")
plt.ylabel("Units Sold")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("\nEDA Completed Successfully!")
