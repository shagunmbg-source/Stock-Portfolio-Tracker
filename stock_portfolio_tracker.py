stock_prices = {
    "TATA": 700,
    "INFY": 1500,
    "RELIANCE": 1400,
    "WIPRO": 300,
    "HDFC": 1800
}

total_investment = 0

print("----- Stock Portfolio Tracker -----")

for stock, price in stock_prices.items():
    qty = int(input(f"Enter quantity of {stock} shares: "))
    total_investment += qty * price

print("\nTotal Investment Value = ₹", total_investment)