import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

portfolio = {
    "AAPL": 10,
    "NVDA": 5,
    "GS": 8,
    "DPZ": 6,
    "MSFT": 7
}

print("Fetching portfolio data...")

data = {}
for stock, shares in portfolio.items():
    history = yf.Ticker(stock).history(period="1y")
    data[stock] = history["Close"]
    print("Fetched: " + stock)

df = pd.DataFrame(data)
df = df.dropna()

start_prices = df.iloc[0]
current_prices = df.iloc[-1]

print("\n--- Portfolio Summary ---\n")

total_invested = 0
total_current = 0
rows = []

for stock, shares in portfolio.items():
    invested = round(start_prices[stock] * shares, 2)
    current = round(current_prices[stock] * shares, 2)
    gain = round(current - invested, 2)
    pct = round((gain / invested) * 100, 1)
    total_invested += invested
    total_current += current
    rows.append({
        "Ticker": stock,
        "Shares": shares,
        "Invested ($)": invested,
        "Current ($)": current,
        "Gain/Loss ($)": gain,
        "Return (%)": pct
    })
    print(f"{stock}: ${invested} → ${current} ({pct}%)")

total_gain = round(total_current - total_invested, 2)
total_pct = round((total_gain / total_invested) * 100, 1)
print(f"\nTotal invested: ${round(total_invested, 2)}")
print(f"Current value: ${round(total_current, 2)}")
print(f"Total gain/loss: ${total_gain} ({total_pct}%)")

summary_df = pd.DataFrame(rows)
summary_df.to_csv("/Users/ryandonsky/Desktop/Coding/portfolio_summary.csv", index=False)
normalized = df / df.iloc[0] * 100
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

for stock in portfolio:
    ax1.plot(normalized.index, normalized[stock], label=stock, linewidth=2)
ax1.set_title("Portfolio Performance — 1 Year (Normalised to 100)")
ax1.set_ylabel("Value (start = 100)")
ax1.legend()
ax1.axhline(y=100, color="black", linewidth=0.5, linestyle="--")

colors = ["#1D9E75" if x > 0 else "#E24B4A" for x in summary_df["Return (%)"]]
ax2.bar(summary_df["Ticker"], summary_df["Return (%)"], color=colors)
ax2.set_title("Individual Stock Returns (%)")
ax2.set_ylabel("Return (%)")
ax2.axhline(y=0, color="black", linewidth=0.5)
for i, row in summary_df.iterrows():
    ax2.text(i, row["Return (%)"] + 0.5, str(row["Return (%)"]) + "%", ha="center", fontsize=10)

plt.tight_layout()
plt.savefig("/Users/ryandonsky/Desktop/Coding/portfolio_chart.png")
plt.show()
print("\nChart saved to Desktop")