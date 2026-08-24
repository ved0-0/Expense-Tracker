# ExpenseTrack

A beginner-friendly command-line personal expense tracker made with Python.
It lets you add, view, delete, and summarize expenses. Your data is saved in a
local JSON file, so it remains available when you run the program again.

## Features

- Add an expense with amount, category, description, and date
- View all saved expenses
- Delete an expense using its ID
- See total spending and category-wise totals
- Save data automatically in `expenses.json`

## Requirements

- Python 3.8 or newer
- No external libraries are needed

## Run the project

1. Download or clone this folder.
2. Open a terminal inside the `ExpenseTrack` folder.
3. Run:

   ```bash
   python expense_tracker.py
   ```

   If your system uses `python3`, run `python3 expense_tracker.py` instead.

## How to use it

Choose a number from the menu:

1. **Add expense** — enter the category, amount, description, and date. Press
   Enter at the date prompt to use today's date.
2. **View expenses** — see all expenses in a table.
3. **Delete expense** — enter the ID shown in the table.
4. **Show summary** — see your overall spending and totals by category.
5. **Exit** — safely closes the app. Data has already been saved.

## Project structure

```text
ExpenseTrack/
├── expense_tracker.py   # Main program
├── expenses.json        # Created automatically after the first expense
└── README.md            # Project documentation
```

## Example

```text
--- Expense Summary ---
Total spending: Rs. 330.00

By category:
Food             Rs. 250.00
Travel           Rs. 80.00
```

## GitHub tip

Commit `expense_tracker.py` and `README.md`. The generated `expenses.json`
contains personal data, so it is normally kept out of Git (see `.gitignore`).
