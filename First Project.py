import yfinance as yf
print("1: Closing Prices")
data = yf.download(["AAPL", "MSFT", "GOOGL"], start="2025-01-01", end="2026-01-01")['Close']
print(data.head())

print("2: Percent Returns")
percent_returns = data.pct_change() * 100  # Positive returns = stock price went up, gains, negative returns = stock price went down, losses
print(percent_returns.head())

print("3: Portfolio Returns")
weights = [0.33, 0.33, 0.33] # Equal weights for each stock
portfolio_returns = percent_returns.dot(weights) # Portfolio returns = percent returns of each stock * their respective weights
print(portfolio_returns.head())

no_na_values = portfolio_returns.dropna() # Drop NA values from portfolio returns
print(no_na_values.head())

no_na_values.to_csv("portfolio_returns.csv") # Save this file to a CSV file
print("Success!")



# Close = very last transaction when stock market closes
# Open = first transaction when stock market opens
# High = highest price of the stock during the trading day
# Low = lowest price of the stock during the trading day
# Volume = number of shares traded during the trading day