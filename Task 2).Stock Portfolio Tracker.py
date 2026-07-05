# Stock Portfolio Tracker
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145
}
stock_list = list(stock_prices.keys())
portfolio = {}
total_investment = 0

print("=" * 45)
print("        STOCK PORTFOLIO TRACKER")
print("=" * 45)
print("\nAvailable Stocks:")
for i, stock in enumerate(stock_list, start=1):
    print(f"{i}. {stock} - ${stock_prices[stock]}")

print("\nEnter 0 to show portfolio")
while True:
    try:
        choice = int(input("\nEnter Stock by number: "))
        if choice == 0:
            break

        if choice < 1 or choice > len(stock_list):
            print("Invalid Index! Please try again.")
            continue
        quantity = int(input("Enter Quantity: "))
        selected_stock = stock_list[choice - 1]
        portfolio[selected_stock] = portfolio.get(selected_stock, 0) + quantity
    except ValueError:
        print("Please enter valid numeric input.")

print("\n" + "=" * 45)
print("          PORTFOLIO SUMMARY")
print("=" * 45)

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_investment += investment
    print(f"\nStock      : {stock}")
    print(f"Price      : ${stock_prices[stock]}")
    print(f"Quantity   : {quantity}")
    print(f"Investment : ${investment}")

print("\n" + "-" * 45)
print(f"Total Investment Value : ${total_investment}")
# Save report
with open("portfolio_report.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("=" * 30 + "\n\n")
    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"Stock      : {stock}\n")
        file.write(f"Price      : ${stock_prices[stock]}\n")
        file.write(f"Quantity   : {quantity}\n")
        file.write(f"Investment : ${investment}\n\n")

    file.write("-" * 30 + "\n")
    file.write(f"Total Investment Value : ${total_investment}")
print("\nPortfolio report has been saved as 'portfolio_report.txt'")
