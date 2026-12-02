# 4. Demand Forecasting

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\riyas\OneDrive\Desktop\Demand Forecasting & Inventory Optimization\Dataset\Demand_Forecasting_Inventory_Cleaned.csv")

df['Date'] = pd.to_datetime(df['Date'])

# Aggregate weekly demand
weekly_demand = df.groupby('Date')['Units_Sold'].sum().sort_index()

# 4-week moving average forecast
forecast = weekly_demand.rolling(window=4).mean()

# Forecast next 4 weeks
future_forecast = [weekly_demand.tail(4).mean()] * 4

print("Last 4 Weeks Actual Demand:")
print(weekly_demand.tail(4))

print("\nNext 4 Weeks Forecast:")
for i, value in enumerate(future_forecast, 1):
    print(f"Week {i}: {value:.2f} units")

# Visualization
plt.figure(figsize=(10, 5))
plt.plot(weekly_demand.index, weekly_demand.values, label="Actual Demand")
plt.plot(weekly_demand.index, forecast.values, label="4-Week Moving Average")
plt.title("Demand Forecasting")
plt.xlabel("Date")
plt.ylabel("Units Sold")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

print("\nDemand Forecasting Completed!")
