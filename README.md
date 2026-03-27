# 🐍 Python Fundamentals — Mini Project

## 📌 Overview

A hands-on Python project covering 7 core concepts — functions, recursion,
generators, exception handling, and file operations — designed for beginners
and Developers.

---

## 🚀 Key Features

- ✅ 7 practical tasks (Beginner → Intermediate)
- ✅ Clean, readable Python code
- ✅ Covers real-world programming concepts
- ✅ No external libraries required

---

## 🧠 Concepts Covered

| Concept | Description |
|---|---|
| Functions | `def`, `*args`, `**kwargs` |
| Data Structures | Dictionaries & Lists |
| Recursion | Factorial using recursive calls |
| Generators | `yield` & Memory Optimization |
| Exception Handling | `try` / `except` / `finally` |
| File Handling | `open()`, `read()`, `write()` with `with` block |

---

## 📂 Tasks Included

### 🔹 Task 1 — User Info Manager
- Created `create_user(name, age, role)` function
- Returns user data as a **dictionary**
- Stores multiple users in a **list**
- Formats names using `.title()`
```python
def create_user(name, age, role):
    return {
        "name": name.title(),
        "age" : age,
        "role": role
    }
```

---

### 🔹 Task 2 — Dynamic Calculator
- Created `calculate_total(*numbers)` using `*args`
- Accepts **unlimited inputs**
- Returns both **sum** and **average**
```python
def calculate_total(*numbers):
    total = sum(numbers)
    avg   = total / len(numbers)
    return total, avg
```

---

### 🔹 Task 3 — Keyword Config System
- Created `system_config(**settings)` using `**kwargs`
- Prints all **key-value** config pairs dynamically
- Supports **default settings** with user overrides
```python
def system_config(**settings):
    for key, value in settings.items():
        print(f"{key}: {value}")
```

---

### 🔹 Task 4 — Factorial Service
- Created `factorial(n)` using **recursion**
- Handles `n = 0` → returns `1`
- Handles **negative numbers** → shows error message
```python
def factorial(n):
    if n < 0:
        return "Error: Factorial undefined for negative numbers"
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

---

### 🔹 Task 5 — Memory Optimization
- Created `square_generator(n)` using `yield`
- Compared **list vs generator** memory usage
- Generator uses ~192 bytes vs ~800,984 bytes for list
```python
def square_generator(n):
    for i in range(1, n + 1):
        yield i * i
```

| | List | Generator |
|---|---|---|
| Memory (n=100,000) | ~800,984 bytes | ~192 bytes |
| Type | `<class 'list'>` | `<class 'generator'>` |
| Reusable | ✅ Yes | ❌ One time |

---

### 🔹 Task 6 — Exception Handling Module
- Takes **numerator** and **denominator** as input
- Handles **divide by zero** and **invalid input**
- Always prints `Program Completed` using `finally`
```python
try:
    result = numerator / denominator
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
except TypeError:
    print("Error: Invalid input — numbers only!")
finally:
    print("Program Completed")
```

---

### 🔹 Task 7 — File Handling
- Created `team_data.txt` with **South Indian employee records**
- Wrote **10 user details** into the file
- Read and displayed full file content
- Verified file is closed using `file.closed`
```python
with open("team_data.txt", "r") as file:
    print(file.read())

print(f"File closed? → {file.closed}")   # True ✅
```

---

## 📁 Project Structure
```
Python-Fundamentals/
│
├── tasks.py            ← All 7 tasks in one file
├── team_data.txt       ← South Indian team records (Task 7)
└── README.md           ← Project documentation
```

---

## ▶️ How to Run

**1. Clone the repository**
```bash
git clone https://github.com/mdshareef786/Python_Task-5.git
```

**2. Navigate to the folder**
```bash
cd Python_Task-5
```

**3. Run the file**
```bash
python tasks.py
```

> ⚠️ Make sure `team_data.txt` is in the **same folder** as `tasks.py` before running Task 7.

---

## 🛠 Technologies Used

- **Language  :** Python 3.x
- **Editor    :** VS Code / Notepad
- **Libraries :** None (Pure Python only)

---

## 📊 Task Summary

| # | Task | Concept | Level |
|---|---|---|---|
| 1 | User Info Manager | Functions, Dict, List | ⭐ Beginner |
| 2 | Dynamic Calculator | `*args` | ⭐ Beginner |
| 3 | Keyword Config | `**kwargs` | ⭐ Beginner |
| 4 | Factorial Service | Recursion | ⭐⭐ Intermediate |
| 5 | Memory Optimization | Generators, `yield` | ⭐⭐ Intermediate |
| 6 | Exception Handling | `try/except/finally` | ⭐⭐ Intermediate |
| 7 | File Handling | File I/O | ⭐⭐ Intermediate |

---

## 👨‍💻 Author

### Syed Mahammad Shareef
📎 GitHub : https://github.com/mdshareef786
💼 Role   : Python Developer
