import csv

# Hardcoded stock prices (dictionary)
stock_prices = {
    "AAPL": 180,   # Apple
    "MSFT": 330,   # Microsoft
    "GOOGL": 140,  # Google
    "TSLA": 260,   # Tesla
    "AMZN": 135    # Amazon
}

# Ask user how many different stocks they want to enter
n = int(input("How many stocks do you want to add to your portfolio? "))

portfolio = {}  # to store stock -> quantity

for _ in range(n):
    stock = input("Enter stock symbol (e.g., AAPL, MSFT): ").upper()
    qty = int(input(f"Enter quantity of {stock}: "))
    if stock in stock_prices:
        portfolio[stock] = qty
    else:
        print(f" {stock} is not in our price list, skipping.")

# Calculate total investment
total_value = 0
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    total_value += value
    print(f"{stock} ({qty} shares) = ${value}")

print("\n Total Investment Value = $", total_value)

# Save results to text file
with open("portfolio.txt", "w") as f:
    f.write("Stock Portfolio Summary\n")
    for stock, qty in portfolio.items():
        f.write(f"{stock} ({qty} shares) = ${qty * stock_prices[stock]}\n")
    f.write(f"\nTotal Investment Value = ${total_value}\n")

# Save results to CSV file
with open("portfolio.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Stock", "Quantity", "Price per Share", "Total Value"])
    for stock, qty in portfolio.items():
        writer.writerow([stock, qty, stock_prices[stock], qty * stock_prices[stock]])
    writer.writerow(["TOTAL", "", "", total_value])

print("\n Results saved to 'portfolio.txt' and 'portfolio.csv'")
