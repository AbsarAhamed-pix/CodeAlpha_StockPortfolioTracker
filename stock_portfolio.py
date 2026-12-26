
# CodeAlpha Internship - Task 2
# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("===================================")
print("     STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, "- $", price)

number = int(input("\nHow many stocks do you want to add? "))

for i in range(number):
    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            price = stock_prices[stock_name]
            investment = price * quantity

            portfolio.append(
                (stock_name, quantity, price, investment)
            )

            total_investment += investment
            print("Stock added successfully!")

        else:
            print("Quantity must be greater than zero.")

    else:
        print("Stock not available!")

print("\n========== PORTFOLIO SUMMARY ==========")

for stock, quantity, price, investment in portfolio:
    print(stock, "| Quantity:", quantity,
          "| Price: $", price,
          "| Investment: $", investment)

print("---------------------------------------")
print("TOTAL INVESTMENT: $", total_investment)
print("=======================================")
print("Thank you for using Stock Portfolio Tracker!")
