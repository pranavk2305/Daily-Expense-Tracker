
# Daily Expense Tracker & Analyzer

A Python command-line application that helps users record, organize, and analyze daily expenses to understand their spending habits and financial patterns.

## Features

- Add expenses with category, amount, and date.
- View all recorded expenses.
- Classify expenses by category.
- Calculate total and average spending.
- Identify highest and lowest expenses.
- Check spending against a configurable threshold.
- Store expense records in a CSV file.
- Load previously saved records automatically.
- Validate user input and handle common errors.

## Technologies Used

- Python 3
- CSV
- Python `datetime` module
- Python `unittest` module

## Screenshots

### 1. Main Menu
![Main Menu](screenshots/01-main-menu.png)

### 2. Adding an Expense
![Add Expense](screenshots/02-add-expense.png)

### 3. Viewing All Expenses
![View Expenses](screenshots/03-view-expenses.png)

### 4. Expense Summary
![Expense Summary](screenshots/04-expense-summary.png)

### 5. Spending Threshold Warning
![Threshold Warning](screenshots/05-threshold-warning.png)

## Project Structure

```text
Daily-Expense-Tracker/
├── main.py
├── expenses.csv
├── requirements.txt
├── README.md
├── .gitignore
├── screenshots/
│   ├── 01-main-menu.png
│   ├── 02-add-expense.png
│   ├── 03-view-expenses.png
│   ├── 04-expense-summary.png
│   └── 05-threshold-warning.png
└── tests/
    └── test_expenses.py
```

## Requirements

- Python 3.10 or newer
- No external Python packages required.

## How to Run

Clone the repository:

```bash
git clone https://github.com/pranavk2305/Daily-Expense-Tracker.git
```

Move into the project directory:

```bash
cd Daily-Expense-Tracker
```

Run the application:

```bash
python main.py
```

## Application Menu

1. Add Expense
2. View All Expenses
3. Category-wise Summary
4. Check Spending Threshold
5. View Expense Analysis
6. Exit

## Expense Categories

- Food
- Transport
- Education
- Shopping
- Other

## Spending Threshold

The default spending threshold is ₹5,000.

It can be changed using the `THRESHOLD` variable in `main.py`.

## Data Storage

Expenses are stored in `expenses.csv` with three fields:

- Category
- Amount
- Date

The application automatically loads previously saved records when it starts.

## Testing

Run automated tests using:

```bash
python -m unittest discover -s tests -v
```

### Test Results

Five automated tests have been implemented to verify:

- Total expense calculation
- Average expense calculation
- Expense count
- Valid categories
- Spending threshold

**Result: 5 tests passed.**

## Author

**Pranav Kumar**

B.Tech Artificial Intelligence and Machine Learning  
K.R. Mangalam University
