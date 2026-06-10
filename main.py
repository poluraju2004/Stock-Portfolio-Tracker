from colorama import Fore, init

from utils import (
    STOCK_PRICES,
    show_available_stocks,
    load_portfolio,
    save_json,
    save_csv,
    save_txt,
    display_portfolio,
    portfolio_analytics
)

init(autoreset=True)

portfolio = load_portfolio()


def add_stock():

    show_available_stocks()

    stock = input(
        "\nEnter Stock Symbol: "
    ).upper()

    if stock not in STOCK_PRICES:
        print(
            Fore.RED +
            "Invalid stock symbol."
        )
        return

    try:

        quantity = int(
            input(
                "Enter Quantity: "
            )
        )

        if quantity <= 0:
            print(
                Fore.RED +
                "Quantity must be positive."
            )
            return

        portfolio[stock] = (
            portfolio.get(stock, 0)
            + quantity
        )

        print(
            Fore.GREEN +
            "Stock added successfully."
        )

    except ValueError:

        print(
            Fore.RED +
            "Please enter a valid number."
        )


def update_stock():

    stock = input(
        "Enter Stock Symbol: "
    ).upper()

    if stock not in portfolio:

        print(
            Fore.RED +
            "Stock not found."
        )

        return

    try:

        quantity = int(
            input(
                "Enter New Quantity: "
            )
        )

        if quantity <= 0:

            print(
                Fore.RED +
                "Quantity must be positive."
            )

            return

        portfolio[stock] = quantity

        print(
            Fore.GREEN +
            "Stock updated successfully."
        )

    except ValueError:

        print(
            Fore.RED +
            "Invalid quantity."
        )


def remove_stock():

    stock = input(
        "Enter Stock Symbol: "
    ).upper()

    if stock in portfolio:

        del portfolio[stock]

        print(
            Fore.GREEN +
            "Stock removed successfully."
        )

    else:

        print(
            Fore.RED +
            "Stock not found."
        )


def save_portfolio():

    save_json(portfolio)
    save_csv(portfolio)
    save_txt(portfolio)

    print(
        Fore.GREEN +
        "Portfolio saved successfully."
    )


while True:

    print("\n")
    print("=" * 50)
    print("      STOCK PORTFOLIO TRACKER")
    print("=" * 50)

    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Update Stock Quantity")
    print("4. Remove Stock")
    print("5. Calculate Investment")
    print("6. Save Portfolio")
    print("7. Load Portfolio")
    print("8. Exit")

    choice = input(
        "\nEnter Choice: "
    )

    if choice == "1":

        add_stock()

    elif choice == "2":

        display_portfolio(
            portfolio
        )

    elif choice == "3":

        update_stock()

    elif choice == "4":

        remove_stock()

    elif choice == "5":

        portfolio_analytics(
            portfolio
        )

    elif choice == "6":

        save_portfolio()

    elif choice == "7":

        portfolio = load_portfolio()

        print(
            Fore.GREEN +
            "Portfolio loaded successfully."
        )

    elif choice == "8":

        confirm = input(
            "Are you sure you want to exit? (y/n): "
        )

        if confirm.lower() == "y":

            save_portfolio()

            print(
                Fore.CYAN +
                "Thank you for using Stock Portfolio Tracker."
            )

            break

    else:

        print(
            Fore.RED +
            "Invalid choice. Try again."
        )