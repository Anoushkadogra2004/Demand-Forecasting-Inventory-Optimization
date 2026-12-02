# 5. Inventory Optimization

import pandas as pd

df = pd.read_csv(r"C:\Users\riyas\OneDrive\Desktop\Demand Forecasting & Inventory Optimization\Dataset\Demand_Forecasting_Inventory_Cleaned.csv")

# Calculate average demand
avg_demand = df['Units_Sold'].mean()

# Safety Stock
df['Safety_Stock'] = (df['Units_Sold'] * 0.20).round()

# Recommended Inventory
df['Recommended_Inventory'] = (
    df['Units_Sold'] + df['Safety_Stock']
)

# Stock Risk
df['Stock_Status'] = df.apply(
    lambda row: 'Low Stock' if row['Inventory_Level'] < row['Reorder_Point']
    else 'Overstock' if row['Inventory_Level'] > row['Units_Sold'] * 3
    else 'Optimal Stock',
    axis=1
)

# Summary
print("Average Demand:", round(avg_demand, 2))

print("\nStock Status Summary:")
print(df['Stock_Status'].value_counts())

print("\nTotal Safety Stock:", df['Safety_Stock'].sum())

print("\nAverage Recommended Inventory:",
      round(df['Recommended_Inventory'].mean(), 2))

print("\nInventory Optimization Completed!")

# Save final dataset
df.to_csv(
    r"C:\Users\riyas\OneDrive\Desktop\Demand Forecasting & Inventory Optimization\Dataset\Demand_Forecasting_Final.csv",
    index=False
)
