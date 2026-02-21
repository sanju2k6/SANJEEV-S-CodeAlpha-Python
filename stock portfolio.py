
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0
portfolio = []

print("📈 Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' to finish\n")

while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not available. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    price = stock_prices[stock_name]
    investment = price * quantity
    total_investment += investment

    portfolio.append((stock_name, quantity, investment))
    print(f"✅ Added {quantity} shares of {stock_name}\n")


print("\n📊 Portfolio Summary")
for stock in portfolio:
    print(f"{stock[0]} - Quantity: {stock[1]}, Value: ₹{stock[2]}")

print(f"\n💰 Total Investment Value: ₹{total_investment}")


with open("portfolio_summary.txt", "w", encoding="utf-8") as file:
    file.write("Stock Portfolio Summary\n")
    for stock in portfolio:
        file.write(f"{stock[0]} - Quantity: {stock[1]}, Value: ₹{stock[2]}\n")
    file.write(f"\nTotal Investment Value: ₹{total_investment}")

print("\n📁 Portfolio saved to 'portfolio_summary.txt'")