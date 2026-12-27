# Lab Chemical Inventory Management System

A tool to manage lab chemicals, with a command-line version and a Flask web version, built with Python and SQLite.

## Features
- Add, view, search, update and delete chemicals
- Low stock and expiry alerts
- Demo storage compatibility warning (not a substitute for SDS)

## How to run
1. python database.py
2. python app.py
   
## Web version
Add, view and delete chemicals in the browser, with expiry and low stock alerts.

```
pip install flask
python database.py
python web.py
```
Open http://127.0.0.1:5000
