stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

# Display available stocks
print("\nAvailable Stocks:")
print("-----------------------------")
print("Stock Name       Price ($)")
print("-----------------------------")

for stock, price in stock_prices.items():
    print(f"{stock:<16} {price}")

print("-----------------------------")

# User input
n = int(input("\nHow many stocks do you want to buy? "))

for i in range(n):

    stock = input("\nEnter stock name: ").upper()

    if stock in stock_prices:

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Enter a valid quantity!")
            continue

        investment = stock_prices[stock] * quantity

        portfolio[stock] = portfolio.get(stock, 0) + quantity

        total_investment += investment

        print("Stock added successfully!")

    else:
        print("Stock not available!")

# Display portfolio
print("\n===== YOUR PORTFOLIO =====")

for stock, quantity in portfolio.items():

    value = stock_prices[stock] * quantity

    print(f"{stock} | Quantity: {quantity} | Value: ${value}")

print("-----------------------------")
print("Total Investment: $", total_investment)

# Save to text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO\n")

    for stock, quantity in portfolio.items():

        value = stock_prices[stock] * quantity

        file.write(f"{stock} - Quantity: {quantity} - Value: ${value}\n")

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully!")