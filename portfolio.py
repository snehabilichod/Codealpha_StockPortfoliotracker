# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 320,
    "GOOG": 135,
    "AMZN": 140
}

portfolio = {}
total_value = 0

print("📈 Welcome to Stock Portfolio Tracker")
print("Available stocks:", list(stock_prices.keys()))

n = int(input("\nHow many different stocks do you want to add? "))

for i in range(n):
    stock = input(f"Enter stock symbol #{i+1}: ").upper()
    qty = int(input(f"Enter quantity of {stock}: "))

    if stock in stock_prices:
        value = stock_prices[stock] * qty
        portfolio[stock] = portfolio.get(stock, 0) + value
        total_value += value
    else:
        print(f"❌ Stock {stock} not found in list.")

print("\nYour Portfolio:")
for stock, value in portfolio.items():
    print(f"{stock}: ${value}")

print("\n💰 Total Investment Value: $", total_value)

save = input("\nDo you want to save this to a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio.txt", "w") as f:
        f.write("Your Portfolio:\n")
        for stock, value in portfolio.items():
            f.write(f"{stock}: ${value}\n")
        f.write(f"\nTotal Investment Value: ${total_value}\n")
    print("✅ Portfolio saved to portfolio.txt")
