# ShopTally: UPI Payment Matching Tool

A small Flask web app that compares a shop's bill list with a bank statement (CSV) and shows which bills are **Paid**, **Pending**, **Double** or **Wrong Amount**.

## How it works
- Bills are stored in a MySQL database.
- The user uploads a bank statement CSV (date, UTR, amount, narration).
- Payments are matched to bills by customer name using a hashmap (Python dictionary).
- Status rules:
  - **PENDING**: no payment found
  - **DOUBLE**: the same UTR appears more than once
  - **WRONG AMOUNT**: paid total differs from the bill amount
  - **PAID**: amount matches

## Tech Stack
Python, Flask, MySQL (MariaDB), HTML, CSS

## Screenshot
![ShopTally output](shoptally-output.jpg)

## Files
- `app.py`: Flask web app
- `matcher.py`: matching logic
- `bank_statement.csv`: sample bank statement
- `templates/index.html`: web page
- `ShopTally.ipynb`: Colab notebook with database setup and step-by-step build.
