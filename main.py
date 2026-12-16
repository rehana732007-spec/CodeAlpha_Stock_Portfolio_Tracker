
import csv
import os

# ==========================================
# STOCK PORTFOLIO TRACKER
# ==========================================

# Predefined sample stock prices
stock_prices = {
    "AAPL": 190,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 180
}

CSV_FILE = "portfolio.csv"


# ==========================================
# FUNCTION 1: LOAD PREVIOUS PORTFOLIO
# ==========================================

def load_portfolio():

    portfolio = {}

    if not os.path.exists(CSV_FILE):
        print("No previous portfolio found.")
        return portfolio

    try:
        with open(CSV_FILE, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:
                stock = row["Stock"]
                quantity = int(row["Quantity"])

                if stock in stock_prices and quantity > 0:
                    portfolio[stock] = (
                        portfolio.get(stock, 0) + quantity
                    )

        print("Previous portfolio loaded successfully!")

    except (ValueError, KeyError, OSError):
        print("Could not read portfolio file. Starting fresh.")
        return {}

    return portfolio


# ==========================================
# FUNCTION 2: DISPLAY AVAILABLE STOCKS
# ==========================================

def display_stocks():

    print("\nAvailable Stocks:")
    print("-" * 35)

    for stock, price in stock_prices.items():
        print(f"{stock}: ${price}")

    print("-" * 35)


# ==========================================
# FUNCTION 3: ADD STOCKS
# ==========================================

def add_stocks(portfolio):

    while True:

        stock_name = input(
            "\nEnter stock symbol (or 'done' to finish): "
        ).upper().strip()

        if stock_name == "DONE":
            break

        if stock_name not in stock_prices:
            print("Stock not available. Please try again.")
            continue

        try:
            quantity = int(
                input("Enter number of shares: ")
            )

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

        except ValueError:
            print("Please enter a valid whole number.")
            continue

        portfolio[stock_name] = (
            portfolio.get(stock_name, 0) + quantity
        )

        print("Stock added successfully!")


# ==========================================
# FUNCTION 4: DISPLAY PORTFOLIO
# ==========================================

def display_portfolio(portfolio):

    print("\n" + "=" * 50)
    print("             PORTFOLIO SUMMARY")
    print("=" * 50)

    if not portfolio:
        print("Your portfolio is empty.")
        return 0

    print(f"{'Stock':<12}{'Quantity':<12}{'Price':<12}{'Value':<12}")
    print("-" * 50)

    total_value = 0

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        value = price * quantity

        total_value += value

        print(
            f"{stock:<12}{quantity:<12}"
            f"${price:<11}${value:<11}"
        )

    print("-" * 50)
    print(f"Total Portfolio Value: ${total_value}")

    return total_value


# ==========================================
# FUNCTION 5: SAVE PORTFOLIO TO CSV
# ==========================================

def save_portfolio(portfolio):

    with open(CSV_FILE, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Stock",
            "Quantity",
            "Price",
            "Total Value"
        ])

        for stock, quantity in portfolio.items():

            price = stock_prices[stock]
            value = price * quantity

            writer.writerow([
                stock,
                quantity,
                price,
                value
            ])

    print("\nPortfolio saved successfully!")
    print("File name:", CSV_FILE)


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    print("=" * 50)
    print("           STOCK PORTFOLIO TRACKER")
    print("=" * 50)

    # Load previous data
    portfolio = load_portfolio()

    # Display available stocks
    display_stocks()

    # Add new stocks
    add_stocks(portfolio)

    # Display portfolio summary
    display_portfolio(portfolio)

    # Save portfolio
    if portfolio:
        save_portfolio(portfolio)

    print("\nThank you for using Stock Portfolio Tracker!")


# ==========================================
# PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()
