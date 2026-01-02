# 💰 Expense Tracker CLI

A simple and efficient command-line expense tracker built using Python. This application allows users to manage daily expenses, view summaries, and export data — all from the terminal.

## 🚀 Features

* Add new expenses with description, amount, and category
* Update existing expenses
* Delete expenses
* View all recorded expenses
* View total expense summary
* View monthly expense summary (current year)
* Export expenses to CSV
* Persistent storage using JSON
* Simple and clean CLI interface

## 🛠 Tech Stack

* **Language:** Python 3
* **Libraries Used:**
   * `argparse` (CLI parsing)
   * `json` (data storage)
   * `datetime` (date handling)
   * `csv` (exporting data)

## 📂 Project Structure
```
expense-tracker/
│
├── expense_tracker.py
├── expenses.json     # Auto-generated
└── README.md
```

## ▶️ How to Run

Make sure Python 3 is installed.
```bash
python expense_tracker.py
```

To see all available commands:
```bash
python expense_tracker.py --help
```

## 📌 Commands & Usage

### ➕ Add Expense
```bash
python expense_tracker.py add --description "Lunch" --amount 20
```

Optional:
```bash
--category Food
```

### 📄 List Expenses
```bash
python expense_tracker.py list
```

### ✏️ Update Expense
```bash
python expense_tracker.py update --id 1 --amount 25
```

### ❌ Delete Expense
```bash
python expense_tracker.py delete --id 2
```

### 📊 Expense Summary
```bash
python expense_tracker.py summary
```

### 📅 Monthly Summary (Current Year)
```bash
python expense_tracker.py summary --month 8
```

### 📤 Export to CSV
```bash
python expense_tracker.py export
```

Creates:
```
expenses.csv
```

## 🧪 Sample Output
```
ID  Date        Description     Amount   Category
1   2024-08-06  Lunch           $20      Food
2   2024-08-06  Dinner          $10      Food
```

## ⚠️ Error Handling

* Prevents negative or zero amounts
* Handles invalid expense IDs
* Prevents crashes due to missing files

## 🔮 Future Enhancements

* Monthly budget limit with alerts
* SQLite database support
* Graphical visualization
* User authentication
* Interactive menu mode

## 📜 License

This project is open-source and free to use for learning and personal projects.

## 🤝 Contributions

Feel free to fork the repository and submit pull requests.