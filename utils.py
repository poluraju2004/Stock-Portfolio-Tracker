import json
import csv
from datetime import datetime
from tabulate import tabulate

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "NFLX": 500,
    "META": 350
}


def show_available_stocks():
    print("\nAvailable Stocks")
    print("-" * 30)

    for stock, price in STOCK_PRICES.items():
        print(f"{stock} : ${price}")


def load_portfolio():
    try:
        with open("portfolio.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}


def save_json(portfolio):
    with open("portfolio.json", "w") as file:
        json.dump(portfolio, file, indent=4)


def save_csv(portfolio):
    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(
            ["Stock Symbol", "Quantity"]
        )

        for stock, quantity in portfolio.items():
            writer.writerow([stock, quantity])


def save_txt(portfolio):
    total, values = calculate_investment(
        portfolio
    )

    with open("portfolio.txt", "w") as file:

        file.write(
            "STOCK PORTFOLIO REPORT\n"
        )

        file.write(
            f"Generated: {datetime.now()}\n\n"
        )

        for stock, quantity in portfolio.items():

            file.write(
                f"{stock} | Qty: {quantity} | Value: ${values[stock]}\n"
            )

        file.write(
            f"\nTotal Investment: ${total}"
        )


def calculate_investment(portfolio):

    total = 0
    values = {}

    for stock, quantity in portfolio.items():

        value = (
            STOCK_PRICES[stock] *
            quantity
        )

        values[stock] = value
        total += value

    return total, values


def display_portfolio(portfolio):

    if not portfolio:
        print("\nPortfolio is empty.")
        return

    table = []

    for stock, quantity in portfolio.items():

        price = STOCK_PRICES[stock]

        value = (
            price *
            quantity
        )

        table.append([
            stock,
            quantity,
            price,
            value
        ])

    print("\nPortfolio Summary")

    print(
        tabulate(
            table,
            headers=[
                "Stock",
                "Quantity",
                "Price",
                "Value"
            ],
            tablefmt="grid"
        )
    )


def portfolio_analytics(portfolio):

    if not portfolio:
        print("\nPortfolio is empty.")
        return

    total, values = calculate_investment(
        portfolio
    )

    highest_stock = max(
        values,
        key=values.get
    )

    lowest_stock = min(
        values,
        key=values.get
    )

    print("\nPortfolio Analytics")
    print("-" * 30)

    print(
        f"Total Investment Value : ${total}"
    )

    print(
        f"Highest Value Stock    : "
        f"{highest_stock} (${values[highest_stock]})"
    )

    print(
        f"Lowest Value Stock     : "
        f"{lowest_stock} (${values[lowest_stock]})"
    )

    print(
        f"Total Stocks           : "
        f"{len(portfolio)}"
    )