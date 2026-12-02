# 2. Data Cleaning

import pandas as pd

df = pd.read_csv(r"C:\Users\riyas\OneDrive\Desktop\Demand Forecasting & Inventory Optimization\Dataset\Demand_Forecasting_Inventory_Raw.csv")

# Check missing values
print("Missing Values:\n", df.isnull().sum())

# Check duplicates
print("\nDuplicate Rows:", df.duplicated().sum())

# Convert Date
df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')

# Remove duplicates
df = df.drop_duplicates()

# Check data types
print("\nData Types:\n", df.dtypes)

# Final dataset
print("\nCleaned Shape:", df.shape)

# Save cleaned dataset
df.to_csv(r"C:\Users\riyas\OneDrive\Desktop\Demand Forecasting & Inventory Optimization\Dataset\Demand_Forecasting_Inventory_Cleaned.csv", index=False)

print("\nData Cleaning Completed Successfully!")
