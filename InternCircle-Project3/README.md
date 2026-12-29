# Personal Expense Tracker

## Project Description
This is a Python-based Personal Expense Tracker that helps users record, view, filter, and analyze their daily expenses.

Expense details are stored in a CSV file for permanent storage.

## Features
- Add new expenses
- View all expenses
- Filter expenses by category
- Filter expenses by month
- View category-wise expense summary
- Calculate total expenses
- Find the biggest expense
- Validate date and amount inputs
- Store expense records in a CSV file

## Technologies Used
- Python 3
- CSV Module
- Datetime Module
- Collections Module

## Project Files
- `expense_tracker.py` – Main Python program
- `expenses.csv` – Stores expense records
- `README.md` – Project documentation

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python expense_tracker.py
```

## Menu Options
1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Expense Summary
5. Exit

## Data Storage
All expense records are stored in `expenses.csv` with the following fields:

- Date
- Category
- Description
- Amount

## Testing
The application was tested with at least 10 sample expense records across two different months.

The CSV data was also checked after restarting the application to verify data persistence.

## Learning Outcomes
- Working with CSV files
- Python functions
- Exception handling
- Input validation
- Date handling
- Data filtering
- Dictionaries and defaultdict
- Menu-driven applications

## Author
By Pradhicksha
InternCircle Python Internship – Project 3