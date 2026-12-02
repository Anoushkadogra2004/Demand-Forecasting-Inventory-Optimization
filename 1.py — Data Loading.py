# 1. Data Loading

import pandas as pd

df = pd.read_csv(r"C:\Users\riyas\OneDrive\Desktop\Demand Forecasting & Inventory Optimization\Dataset\Demand_Forecasting_Inventory_Raw.csv")

print("Dataset Loaded Successfully!")
print("Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Names:")
print(df.columns.tolist())
