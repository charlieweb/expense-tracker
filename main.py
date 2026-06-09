import csv
from datetime import date
from pathlib import Path

CSV_FILE = Path("transactions.csv")
FIELDNAMES = ["type", "amount", "date", "description"]


def load_transactions():
    """Load all transactions from the CSV file.

    Returns an empty list if the file does not exist yet.
    The file is created on the first transaction via save_transactions().
    """
    if not CSV_FILE.exists():
        return []

    with CSV_FILE.open(newline="") as file:
        reader = csv.DictReader(file)
        transactions = []
        for row in reader:
            transactions.append({
                "type": row["type"],
                "amount": float(row["amount"]),
                "date": row["date"],
                "description": row["description"],
            })
        return transactions


def save_transactions(transactions):
    """Save all transactions to the CSV file.

    Creates transactions.csv automatically if it does not exist.
    """
    with CSV_FILE.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for transaction in transactions:
            writer.writerow({
                "type": transaction["type"],
                "amount": transaction["amount"],
                "date": transaction["date"],
                "description": transaction["description"],
            })


def add_transaction(transactions, transaction_type, amount, expense_date, description):
    """Add a transaction and save it to the CSV file."""
    transactions.append({
        "type": transaction_type,
        "amount": amount,
        "date": expense_date,
        "description": description,
    })
    save_transactions(transactions)
    print("Saved to transactions.csv")


def display_options():
    """Display the available options to the user."""
    print("\n--- Expense Tracker ---")
    print("1. Add income")
    print("2. Add expense")
    print("3. View all transactions")
    print("4. View all income")
    print("5. View all expenses")
    print("6. View transactions by month")
    print("7. Exit")


def print_transactions(transactions, title):
    """Print a list of transactions."""
    print(f"\n--- {title} ---")
    if not transactions:
        print("No records found.")
        return

    for transaction in transactions:
        print(
            f"{transaction['date']} | {transaction['type']:7} | "
            f"${transaction['amount']:8.2f} | {transaction['description']}"
        )

    total = sum(transaction["amount"] for transaction in transactions)
    print(f"\nTotal: ${total:.2f}")


def add_income(transactions):
    """Add an income entry from user input."""
    amount = float(input("Enter the amount of income: "))
    description = input("Enter the description of income: ")
    date_input = input("Enter the date (YYYY-MM-DD, or press Enter for today): ").strip()
    expense_date = date_input or str(date.today())
    add_transaction(transactions, "income", amount, expense_date, description)


def add_expense(transactions):
    """Add an expense entry from user input."""
    amount = float(input("Enter the amount of expense: "))
    description = input("Enter the description of expense: ")
    date_input = input("Enter the date (YYYY-MM-DD, or press Enter for today): ").strip()
    expense_date = date_input or str(date.today())
    add_transaction(transactions, "expense", amount, expense_date, description)


def view_all_transactions(transactions):
    """View every transaction loaded from the CSV file."""
    print_transactions(transactions, "All Transactions")


def view_all_income(transactions):
    """View only income transactions."""
    income = [t for t in transactions if t["type"] == "income"]
    print_transactions(income, "All Income")


def view_all_expenses(transactions):
    """View only expense transactions."""
    expenses = [t for t in transactions if t["type"] == "expense"]
    print_transactions(expenses, "All Expenses")


def group_by_month(transactions):
    """Group transactions by month (YYYY-MM)."""
    grouped = {}
    for transaction in transactions:
        month = transaction["date"][:7]
        grouped.setdefault(month, []).append(transaction)
    return grouped


def format_month(month):
    """Turn YYYY-MM into a readable label like June 2026."""
    year, month_number = month.split("-")
    return date(int(year), int(month_number), 1).strftime("%B %Y")


def get_transactions_for_month(transactions, month):
    """Return all transactions for a given month (YYYY-MM)."""
    month = month[:7]
    return [t for t in transactions if t["date"].startswith(month)]


def get_month_totals(month_transactions):
    """Return income, expenses, and balance for a list of transactions."""
    income = sum(t["amount"] for t in month_transactions if t["type"] == "income")
    expenses = sum(t["amount"] for t in month_transactions if t["type"] == "expense")
    balance = income - expenses
    return income, expenses, balance


def print_month_summary(month, month_transactions):
    """Print income, expenses, balance, and transactions for one month."""
    income, expenses, balance = get_month_totals(month_transactions)

    print(f"\n--- {format_month(month)} Summary ---")
    print(f"Income:                     ${income:8.2f}")
    print(f"Expenses:                   ${expenses:8.2f}")
    print(f"Balance (Income - Expense): ${balance:8.2f}")

    income_transactions = [t for t in month_transactions if t["type"] == "income"]
    expense_transactions = [t for t in month_transactions if t["type"] == "expense"]

    if income_transactions:
        print("\nIncome:")
        for transaction in income_transactions:
            print(
                f"  {transaction['date']} | ${transaction['amount']:8.2f} | "
                f"{transaction['description']}"
            )

    if expense_transactions:
        print("\nExpenses:")
        for transaction in expense_transactions:
            print(
                f"  {transaction['date']} | ${transaction['amount']:8.2f} | "
                f"{transaction['description']}"
            )


def view_transactions_by_month(transactions):
    """Show transactions grouped by month."""
    month_input = input(
        "Enter month (YYYY-MM) for income - expense summary, "
        "or press Enter to show all months: "
    ).strip()

    if month_input:
        month = month_input[:7]
        month_transactions = get_transactions_for_month(transactions, month)

        if not month_transactions:
            print(f"No transactions found for {format_month(month)}.")
            return

        print_month_summary(month, month_transactions)
        return

    grouped = group_by_month(transactions)
    print("\n--- Transactions by Month ---")

    if not grouped:
        print("No records found.")
        return

    for month in sorted(grouped.keys()):
        month_transactions = grouped[month]
        income, expenses, balance = get_month_totals(month_transactions)

        print(f"\n{format_month(month)}")
        print(f"  Income:                     ${income:8.2f}")
        print(f"  Expenses:                   ${expenses:8.2f}")
        print(f"  Balance (Income - Expense): ${balance:8.2f}")


def main():
    transactions = load_transactions()

    if CSV_FILE.exists():
        print(f"Loaded {len(transactions)} transaction(s) from {CSV_FILE}")
    else:
        print(
            f"No data file found. {CSV_FILE} will be created "
            "when you add your first transaction."
        )

    while True:
        display_options()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_income(transactions)
        elif choice == "2":
            add_expense(transactions)
        elif choice == "3":
            view_all_transactions(transactions)
        elif choice == "4":
            view_all_income(transactions)
        elif choice == "5":
            view_all_expenses(transactions)
        elif choice == "6":
            view_transactions_by_month(transactions)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
