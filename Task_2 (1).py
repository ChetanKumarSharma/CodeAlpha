# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 135,
    "AMZN": 140,
    "MSFT": 310
}

portfolio = {}
total_investment = 0

print("Welcome to the Stock Portfolio Tracker!")
print("Available stocks and prices (USD):")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter the stocks you own (type 'done' to finish):")

while True:
    stock_name = input("Enter stock symbol (e.g., AAPL): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print("Stock not found. Please enter a valid symbol.")
        continue
    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        if quantity < 0:
            print("Quantity cannot be negative.")
            continue
        if stock_name in portfolio:
            portfolio[stock_name] += quantity
        else:
            portfolio[stock_name] = quantity
    except ValueError:
        print("Please enter a valid integer for quantity.")

# Calculate total investment
print("\nYour Portfolio Summary:")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    total_investment += value
    print(f"{stock}: {quantity} shares x ${price} = ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

# Optional: Save to file
save_option = input("\nWould you like to save this summary to a file? (yes/no): ").lower()
if save_option == "yes":
    filename = "portfolio_summary.txt"
    with open(filename, "w") as file:
        file.write("Portfolio Summary:\n")
        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            value = price * quantity
            file.write(f"{stock}: {quantity} shares x ${price} = ${value}\n")
        file.write(f"\nTotal Investment Value: ${total_investment}\n")
    print(f"Summary saved to {filename}")
else:
    print("Summary not saved.")
