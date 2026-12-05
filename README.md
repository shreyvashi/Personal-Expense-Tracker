# 💰 Personal Expense Tracker

A command-line based Personal Expense Tracker built using Python. This project allows users to manage daily expenses, calculate spending, and organize expenses by category.

## 🚀 Features

- **Add Expense:** Add expenses with name, amount, and category.
- **View Expenses:** Display all recorded expenses.
- **Total Expense:** Calculate total spending.
- **Highest Expense:** Find the highest individual expense.
- **Category Summary:** Calculate spending for each category.
- **Delete Expense:** Remove an existing expense.
- **JSON Data Storage:** Save expenses permanently using JSON.
- **Data Persistence:** Retrieve previously saved expenses when restarting the application.

## 🛠️ Technologies Used

- Python
- JSON
- Python File Handling

## 📂 Project Structure

```text
Personal-Expense-Tracker/
│
├── main.py
├── expenses.json
└── README.md
```

## ⚙️ How to Run

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd Personal-Expense-Tracker
```

**3. Run the application**

```bash
python main.py
```

## 💾 Data Storage

This project uses Python's built-in `json` module to store expenses in `expenses.json`.

- `json.load()` – Loads previously saved expenses.
- `json.dump()` – Saves updated expenses.
- File handling – Reads and writes expense data.

Your expenses remain available even after restarting the application.

## 📚 Concepts Practiced

- Python Variables and Data Types
- Lists and Dictionaries
- Conditional Statements
- Loops
- Functions and Recursion
- File Handling
- JSON Module
- List Operations

## 🔮 Future Improvements

- Exception Handling
- Expense Date Tracking
- Monthly Expense Reports
- Better User Interface
- Export Expense Reports

## 👨‍💻 Author

**Shrey Vashi**

GitHub: [@shreyvashi](https://github.com/shreyvashi)

---

*Built as a Python learning project to practice programming fundamentals and data persistence.*