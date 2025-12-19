stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 155,
}

portfolio = {}
total_value = 0

print("📈 Stock Portfolio Tracker")

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found in price list!")
        continue

    qty = int(input("Enter quantity: "))
    portfolio[stock] = qty
    total_value += qty * stock_prices[stock]

print("\nYour Portfolio:")
for s, q in portfolio.items():
    print(f"{s} - Qty: {q} | Value: ₹{q * stock_prices[s]}")

print("\n💰 Total Investment Value:", total_value)

# Optional file save
save = input("Save to file? (y/n): ").lower()
if save == "y":
    with open("portfolio.txt", "w") as f:
        f.write("Stock Portfolio Summary\n")
        f.write("------------------------\n")
        for s, q in portfolio.items():
            f.write(f"{s}: {q} units = {q * stock_prices[s]}\n")
        f.write(f"\nTotal Investment = ₹{total_value}\n")

    print("📄 Saved as portfolio.txt")