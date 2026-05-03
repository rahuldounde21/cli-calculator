# 🧮 CLI Calculator

A simple, beginner-friendly command-line calculator built with pure Python.
No external libraries, no complex concepts — just clean, readable Python basics.

---

## 📋 Description

CLI Calculator is a terminal-based application that lets you perform four basic
arithmetic operations. It runs in a continuous loop, handles invalid inputs
gracefully, and exits cleanly when you're done — making it a perfect first
Python project.

---

## ✨ Features

- ➕ **Addition** — Add two numbers
- ➖ **Subtraction** — Subtract one number from another
- ✖️  **Multiplication** — Multiply two numbers
- ➗ **Division** — Divide with zero-division protection
- 🔁 **Continuous loop** — Keeps running until you choose to exit
- 🛡️ **Input validation** — Handles letters, symbols, and wrong menu choices
- 🚫 **Division by zero** — Shows a friendly error instead of crashing

---

## ▶️ How to Run

**Step 1 — Make sure Python is installed**

Open your terminal and run:
```
python --version
```
You should see Python 3.x.x. If not, download Python from https://python.org.

**Step 2 — Download the file**

Save `calculator.py` to any folder on your computer, for example your Desktop.

**Step 3 — Open a terminal in that folder**

- **Windows:** Open Command Prompt or PowerShell, then `cd` to the folder.
- **Mac/Linux:** Open Terminal, then `cd` to the folder.

Example:
```
cd Desktop
```

**Step 4 — Run the program**

```
python calculator.py
```

**Step 5 — Use the calculator**

- Type a number (1–5) from the menu and press **Enter**.
- Enter the two numbers when prompted.
- The result is displayed immediately.
- Repeat as many times as you like.
- Type **5** and press **Enter** to exit.

---

## 💻 Example Output

```
Welcome to the CLI Calculator!
Type a menu number and press Enter to continue.

===================================
       SIMPLE CLI CALCULATOR
===================================
  1. Addition       (+)
  2. Subtraction    (-)
  3. Multiplication (×)
  4. Division       (÷)
  5. Exit
===================================
  Enter your choice (1-5): 1

  Enter first number  : 12
  Enter second number : 8

-----------------------------------
  Addition: 12.0 + 8.0
  Result : 20
-----------------------------------

===================================
       SIMPLE CLI CALCULATOR
===================================
  ...
  Enter your choice (1-5): 4

  Enter first number  : 10
  Enter second number : 0

-----------------------------------
  Division: 10.0 ÷ 0.0
  Result : Error: Cannot divide by zero!
-----------------------------------

===================================
  Enter your choice (1-5): 5

  Thanks for using CLI Calculator. Goodbye! 👋
```

---

## 🛠️ Technologies Used

Only core Python 3 built-ins — no pip installs required:

| Concept       | Where it's used                              |
|---------------|----------------------------------------------|
| `functions`   | Each operation and helper is its own function|
| `while` loop  | Keeps the calculator running continuously    |
| `if-elif-else`| Picks the right operation from the menu      |
| `try-except`  | Catches non-numeric input without crashing   |
| `input/print` | All user interaction                         |
| `f-strings`   | Clean, readable result display               |

---

## 🚀 Bonus — Improvements to Try

Here are **3 beginner-friendly challenges** to level up this project:

**1. 📜 History log**
After each calculation, store the result in a list and add a new menu option
(e.g., option 6) that prints all previous calculations in the current session.

```python
history = []
# After calculating: history.append(f"{num1} {symbol} {num2} = {result}")
```

**2. 🔁 Use the previous result**
After a calculation, ask "Use this result as the first number for next
calculation? (yes/no)". If yes, skip `get_number()` for the first number and
reuse the last result automatically.

**3. 💪 Add more operations**
Extend the menu with:
- **Modulus (%)** — remainder after division (`10 % 3 = 1`)
- **Exponent (^)** — power of a number (`2 ^ 8 = 256`)

Both use the same pattern as the existing four functions — great practice!

---

## 👤 Author

Built as a beginner Python learning project.
Feel free to modify, experiment, and make it your own!
