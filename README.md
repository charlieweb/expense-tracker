# Expense Tracker

A simple command-line expense tracker built in Python. Track income and expenses from the terminal, save everything to a CSV file, and view monthly summaries with an income minus expense balance.

## Features

- **Add income** — record money received (paycheck, freelance, etc.)
- **Add expenses** — record spending with a description
- **View transactions** — see all records, or filter by income or expenses only
- **Monthly summaries** — group transactions by month and calculate balance (income − expenses)
- **Persistent storage** — data is saved to `transactions.csv` and loaded automatically on startup

## Requirements

- Python 3.8 or newer
- No external packages — uses only the Python standard library (`csv`, `datetime`, `pathlib`)

## Getting Started

1. Clone or download this project.
2. Open a terminal in the project folder.
3. Run the program:

```bash
python main.py
```

On startup, the app loads any existing data from `transactions.csv` and shows the menu. If the file does not exist yet, it is created automatically when you add your first income or expense.

## Menu Options

| Option | Description |
|--------|-------------|
| 1 | Add income |
| 2 | Add expense |
| 3 | View all transactions |
| 4 | View all income |
| 5 | View all expenses |
| 6 | View transactions by month |
| 7 | Exit |

## Usage Examples

### Add an expense

```
Enter your choice: 2
Enter the amount of expense: 50
Enter the description of expense: Lunch
Enter the date (YYYY-MM-DD, or press Enter for today): 
Saved to transactions.csv
```

### Add income

```
Enter your choice: 1
Enter the amount of income: 2000
Enter the description of income: Paycheck
Enter the date (YYYY-MM-DD, or press Enter for today): 2026-06-01
Saved to transactions.csv
```

### View a specific month (income − expense)

```
Enter your choice: 6
Enter month (YYYY-MM) for income - expense summary, or press Enter to show all months: 2026-06

--- June 2026 Summary ---
Income:                     $ 2000.00
Expenses:                   $   50.00
Balance (Income - Expense): $ 1950.00

Income:
  2026-06-01 | $ 2000.00 | Paycheck

Expenses:
  2026-06-09 | $   50.00 | Lunch
```

Press **Enter** without entering a month to see a summary for every month at once.

## Data Storage

Transactions are stored in `transactions.csv` with the following columns:

| Column | Description |
|--------|-------------|
| `type` | `income` or `expense` |
| `amount` | Dollar amount (number) |
| `date` | Date in `YYYY-MM-DD` format |
| `description` | What the transaction was for |

Example CSV:

```csv
type,amount,date,description
income,2000.0,2026-06-01,Paycheck
expense,50.0,2026-06-09,Lunch
```

Data persists between runs — when you restart the program, your previous transactions are loaded automatically.

## Project Structure

```
expense-tracker/
├── main.py            # Main application
├── transactions.csv   # Saved transaction data (created on first save)
└── README.MD          # Project documentation
```

## How It Works

The program is built with basic Python functions — no classes or external frameworks.

**Data functions**
- `load_transactions()` — reads records from the CSV file
- `save_transactions()` — writes all records back to the CSV file
- `add_transaction()` — adds a new record and saves immediately

**View functions**
- `view_all_transactions()`, `view_all_income()`, `view_all_expenses()` — display filtered lists
- `view_transactions_by_month()` — monthly grouping and summaries

**Summary functions**
- `group_by_month()` — groups transactions by `YYYY-MM`
- `get_month_totals()` — calculates income, expenses, and balance for a month
- `print_month_summary()` — prints a formatted monthly report

## Balance Calculation

For each month:

```
Balance = Total Income − Total Expenses
```

- **Positive balance** — you earned more than you spent
- **Negative balance** — you spent more than you earned

## License

This project is for educational purposes as part of a Python learning course Code In Place is a learning course made by Stanford University.
