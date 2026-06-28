stock_prices = {
    "FKRT": 180,
    "TSLA": 250,
    "MSFT": 320,
    "GOOGL": 140,
    "AMZN": 130
}

portfolio = {}
total_investment = 0

print("Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("stock not found. Try again.")
        continue
    
    quantity = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\nyour portfolio:")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_investment += value
    print(f"{stock}: {qty} shares  ${value}")

print("\nTotal Investment Value:", total_investment)

save_choice = input("Do you want to save the result to a file? (y/n): ").lower()
if save_choice == "y":
    with open("portfolio.txt", "w") as f:
        f.write("stock portfolio Tracker\n")
        for stock, qty in portfolio.items():
            f.write(f"{stock}: {qty} shares → ${stock_prices[stock] * qty}\n")
        f.write(f"\nTotal Investment Value: {total_investment}\n")
    print("portfolio saved to portfolio.txt")
