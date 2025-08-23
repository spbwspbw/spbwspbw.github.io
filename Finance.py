import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Request stock data from the URL
stock_codes = []
investment_ratios = []
while True:
    stock_code = input("Enter stock code (enter 'END' to finish): ")
    if stock_code == 'END':
        break
    investment_ratio = float(input("Enter investment ratio: "))
    stock_codes.append(stock_code)
    investment_ratios.append(investment_ratio)

# Step 2: Initialize asset value
asset_value = [10000]
stock_dfs = []
for i, stock_code in enumerate(stock_codes):
    url = f"https://query1.finance.yahoo.com/v7/finance/download/{stock_code}?period1=1265846400&period2=1675123200&interval=1d&events=history&includeAdjustedClose=true"
    stock_df = pd.read_csv(url)
    stock_dfs.append(stock_df)

# Step 3: Calculate the asset value for each day
dates = stock_df['Date']
for i in range(1, len(dates)):
    total_investment = 0
    for j, stock_df in enumerate(stock_dfs):
        stock_open = stock_df.loc[i, 'Open']
        stock_close = stock_df.loc[i, 'Close']
        stock_hold = stock_invest / stock_open
        stock_invest = asset_value[-1] * investment_ratios[j] / len(stock_codes)
        total_investment += stock_invest / stock_close * stock_hold
    asset_value.append(total_investment)

# Step 4: Create the result table
table = pd.DataFrame({'Date': dates, 'Asset Value': asset_value})
for i, stock_code in enumerate(stock_codes):
    table[f'{stock_code} Open'] = stock_dfs[i]['Open']
    table[f'{stock_code} Close'] = stock_dfs[i]['Close']
    table[f'{stock_code} Stock Hold'] = np.array(table[f'Asset Value']) * investment_ratios[i] / len(stock_codes) / np.array(table[f'{stock_code} Open'])
    table[f'{stock_code} Investment'] = np.array(table[f'Asset Value']) * investment_ratios[i] / len(stock_codes)

# Step 5: Plot the asset value over time
plt.figure(figsize=(20,10))
plt.plot(dates, np.log(asset_value))
plt.xlabel('Date')
plt.ylabel('Log of Asset Value')
plt.show()

# Step 6: Save the result table
table.to_csv('asset_value.csv', index=False)
