import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sector_map = {
    'Tech': ['AAPL', 'MSFT', 'NVDA', 'ORCL', 'ADBE', 'CRM', 'AMD', 'INTC', 'CSCO', 'QCOM'],
    'Finance': ['JPM', 'BAC', 'GS', 'MS', 'WFC', 'C', 'BLK', 'AXP', 'V', 'MA'],
    'Health': ['UNH', 'JNJ', 'LLY', 'ABBV', 'MRK', 'TMO', 'PFE', 'AMGN', 'GILD', 'ISRG'],
    'Energy': ['XOM', 'CVX', 'COP', 'SLB', 'EOG', 'MPC', 'PSX', 'VLO', 'OXY', 'DVN']
}

all_tickers = [ticker for sublist in sector_map.values() for ticker in sublist]

# Downloading the Data
print("Accessing market data...")
data = yf.download(all_tickers, start="2021-01-01", auto_adjust=True)['Close']

# Exploratory Analysis
print(data.head())
print(data.shape)
print(data.info())
print(data.isnull().sum())


# Data Processing: Log Returns & Sector Medians
log_returns = np.log(data / data.shift(1))

sector_returns = pd.DataFrame()
for sector, tickers in sector_map.items():
    valid_tickers = [t for t in tickers if t in log_returns.columns]
    if valid_tickers:
        sector_returns[sector] = log_returns[valid_tickers].median(axis=1)

# Calculate Cumulative Growth (Base 100)
cumulative_growth = np.exp(sector_returns.cumsum()) * 100

# Create a figure with 1 row and 2 columns
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))

# Plot 1: Cumulative Growth
for sector in cumulative_growth.columns:
    ax1.plot(cumulative_growth.index, cumulative_growth[sector], label=sector, linewidth=2)

ax1.set_title('Absolute Sector Growth (Post-Pandemic)', fontsize=15, fontweight='bold')
ax1.set_ylabel('Portfolio Value (Started at $100)')
ax1.legend()
ax1.grid(alpha=0.2)

# Plot 2: Correlation Matrix
corr_matrix = sector_returns.corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', cbar_kws={'label': 'Correlation Coefficient'})
ax2.set_title('Inter-Sector Correlation Matrix', fontsize=15, fontweight='bold')

# Adjust layout to prevent overlapping
plt.tight_layout()
plt.show()
