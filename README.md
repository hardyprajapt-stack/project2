# project2
pattern generator and number analyzer


# 🔢 Pattern Generator and Number Analyzer

A beginner-friendly **Python console application** that combines two useful programming tasks in one menu-driven program:

* ⭐ Generate a triangle pattern using `*`
* 🔢 Analyze a range of numbers as **Even or Odd**
* ➕ Calculate the **sum of numbers** in a given range
* 🛡️ Handle invalid numeric input using `try-except`
* 📋 Use a simple interactive menu system
* 🔄 Continue running until the user selects Exit

This project demonstrates important Python fundamentals such as **functions, loops, conditions, user input, type conversion, exception handling, and menu-driven programming**.

---

## 📌 Project Overview

The **Pattern Generator and Number Analyzer** is a console-based Python project designed to practice basic programming logic.

The project is implemented in **two parts**:

### Part 1 — Without `try-except`

The first version assumes that the user enters valid numeric values.

It focuses mainly on:

* Functions
* `input()`
* `int()`
* `if-else`
* `for` loops
* `while` loop
* `range()`
* `%` modulus operator
* String multiplication
* Menu-driven programming

### Part 2 — With `try-except`

The second version improves the first program by adding **exception handling**.

If the user enters invalid numeric input such as:

```text
abc
hello
10.5
```

instead of crashing, the program displays:

```text
Please enter a valid number!
```

---

# 🎯 Project Objectives

The main objectives of this project are:

1. Understand Python functions.
2. Learn how to take input from users.
3. Convert input strings into integers.
4. Generate patterns using loops.
5. Identify Even and Odd numbers.
6. Calculate the sum of a number range.
7. Validate user input.
8. Understand `try-except`.
9. Build a menu-driven application.
10. Practice reusable programming logic.

---

# 🛠️ Technologies Used

| Technology   | Purpose                     |
| ------------ | --------------------------- |
| 🐍 Python    | Main programming language   |
| `input()`    | User input                  |
| `int()`      | Convert input into integers |
| `if-else`    | Decision making             |
| `for` loop   | Repeating operations        |
| `while` loop | Continuous menu             |
| `%` operator | Even/Odd checking           |
| `try-except` | Error handling              |
| Functions    | Code organization           |

---

# 📂 Project Structure

```text
Pattern-Generator-and-Number-Analyzer/
│
├── Pattern Generator and Number Analyzer.py
├── README.md
└── Screenshots/
    └── output.png
```

---

# ⭐ Part 1 — Without try-except

The first version of the program does not use exception handling.

```python
def pattern_generator():
    rows = int(input("Enter the number of rows for the triangle: "))

    if rows <= 0:
        print("Row count must be positive!")
        return

    for i in range(1, rows + 1):
        print("*" * i)


def number_analyzer():
    start = int(input("Enter the start of the range: "))
    end = int(input("Enter the end of the range: "))

    if end <= start:
        print("End number must be greater than start number!")
        return

    total = 0

    for num in range(start, end + 1):

        if num % 2 == 0:
            print(num, "is Even")
        else:
            print(num, "is Odd")

        total += num

    print("Sum of all numbers:", total)


def main():

    print("Welcome to the Pattern Generator and Number Analyzer!")

    while True:

        print("\nMenu:")
        print("1. Generate Pattern")
        print("2. Analyze Numbers")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            pattern_generator()

        elif choice == "2":
            number_analyzer()

        elif choice == "3":
            print("Thank you for using the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# Program start
main()
```

---

# 🔹 Part 1 — Pattern Generator

The `pattern_generator()` function creates a triangle pattern.

### Step 1 — Take rows

```python
rows = int(input("Enter the number of rows for the triangle: "))
```

The user enters the number of rows.

Example:

```text
5
```

---

### Step 2 — Validate rows

```python
if rows <= 0:
    print("Row count must be positive!")
    return
```

The program does not allow:

```text
0
-1
-5
```

---

### Step 3 — Generate pattern

```python
for i in range(1, rows + 1):
    print("*" * i)
```

For 5 rows:

```text
*
**
***
****
*****
```

### How it works

```text
i = 1 → *
i = 2 → **
i = 3 → ***
i = 4 → ****
i = 5 → *****
```

The expression:

```python
"*" * i
```

repeats the `*` character `i` times.

---

# 🔹 Part 1 — Number Analyzer

The `number_analyzer()` function analyzes numbers between a starting and ending value.

Example:

```text
Start = 1
End = 5
```

The program checks:

```text
1
2
3
4
5
```

---

## Even and Odd Checking

The program uses the modulus operator:

```python
num % 2
```

If the remainder is `0`:

```python
num % 2 == 0
```

the number is **Even**.

Otherwise, it is **Odd**.

Example:

```text
2 % 2 = 0 → Even
3 % 2 = 1 → Odd
4 % 2 = 0 → Even
5 % 2 = 1 → Odd
```

---

# ➕ Sum Calculation

The program starts with:

```python
total = 0
```

Then:

```python
total += num
```

adds every number to the total.

For:

```text
1 to 5
```

the calculation is:

```text
1 + 2 + 3 + 4 + 5 = 15
```

Output:

```text
Sum of all numbers: 15
```

---

# ⭐ Part 2 — With try-except

Part 2 improves the program by adding exception handling.

```python
def pattern_generator():

    try:

        rows = int(input("Enter the number of rows for the triangle: "))

        if rows <= 0:
            print("Row count must be positive!")
            return

        for i in range(1, rows + 1):
            print("*" * i)

    except ValueError:
        print("Please enter a valid number!")
```

---

# 🛡️ Why use try-except?

Normally:

```python
rows = int(input())
```

expects a valid integer.

If the user enters:

```text
abc
```

Python cannot convert it into an integer.

Without exception handling, the program can stop with an error.

With:

```python
try:
    ...
except ValueError:
    ...
```

the program handles the problem safely.

---

# 🔹 ValueError

The program catches:

```python
ValueError
```

when invalid input is given where an integer is required.

Example:

```text
Enter the number of rows for the triangle: abc
```

Output:

```text
Please enter a valid number!
```

---

# 🔢 Part 2 — Number Analyzer

The second version also protects numeric input inside `number_analyzer()`.

```python
try:

    start = int(input("Enter the start of the range: "))
    end = int(input("Enter the end of the range: "))

    ...

except ValueError:

    print("Please enter a valid number!")
```

This prevents the program from crashing when the user enters invalid input.

---

# 📋 Main Menu

The `main()` function controls the complete application.

```text
Welcome to the Pattern Generator and Number Analyzer!

Menu:
1. Generate Pattern
2. Analyze Numbers
3. Exit
```

The user selects an option.

---

## Option 1

```text
1
```

calls:

```python
pattern_generator()
```

---

## Option 2

```text
2
```

calls:

```python
number_analyzer()
```

---

## Option 3

```text
3
```

ends the program using:

```python
break
```

---

# 🔄 Why use while True?

The program uses:

```python
while True:
```

This keeps showing the menu continuously.

Example:

```text
Menu
↓
User selects 1
↓
Pattern generated
↓
Menu appears again
↓
User selects 2
↓
Numbers analyzed
↓
Menu appears again
↓
User selects 3
↓
Program exits
```

---

# ❌ Invalid Menu Choice

If the user enters:

```text
7
```

the program displays:

```text
Invalid choice. Please try again.
```

The menu then appears again.

---

# 🧠 Complete Program Flow

```text
START
  │
  ▼
Display Welcome Message
  │
  ▼
Display Menu
  │
  ├──── 1 ────► Pattern Generator
  │               │
  │               ▼
  │          Generate *
  │               │
  │               ▼
  │          Return to Menu
  │
  ├──── 2 ────► Number Analyzer
  │               │
  │               ▼
  │          Check Even/Odd
  │               │
  │               ▼
  │          Calculate Sum
  │               │
  │               ▼
  │          Return to Menu
  │
  ├──── 3 ────► Exit
  │
  └──── Other ─► Invalid Choice
                  │
                  ▼
              Return to Menu
```

---

# 🧪 Example 1 — Pattern Generator

Input:

```text
Enter your choice (1/2/3): 1
Enter the number of rows for the triangle: 5
```

Output:

```text
*
**
***
****
*****
```

---

# 🧪 Example 2 — Number Analyzer

Input:

```text
Enter your choice (1/2/3): 2

Enter the start of the range: 1
Enter the end of the range: 5
```

Output:

```text
1 is Odd
2 is Even
3 is Odd
4 is Even
5 is Odd

Sum of all numbers: 15
```

---

# 🧪 Example 3 — Invalid Number

Input:

```text
Enter your choice (1/2/3): 1
Enter the number of rows for the triangle: abc
```

Part 2 output:

```text
Please enter a valid number!
```

The program continues running.

---

# 🧪 Example 4 — Invalid Range

Input:

```text
Enter the start of the range: 10
Enter the end of the range: 5
```

Output:

```text
End number must be greater than start number!
```

---

# 📚 Python Concepts Practiced

This project covers the following Python fundamentals:

### 1. Variables

```python
total = 0
```

### 2. User Input

```python
input()
```

### 3. Type Conversion

```python
int()
```

### 4. Functions

```python
def pattern_generator():
```

### 5. Conditions

```python
if
elif
else
```

### 6. Loops

```python
for
while
```

### 7. Range

```python
range(start, end + 1)
```

### 8. Modulus Operator

```python
%
```

### 9. String Multiplication

```python
"*" * i
```

### 10. Exception Handling

```python
try:
except
```

### 11. `return`

```python
return
```

### 12. `break`

```python
break
```

### 13. F-Strings

Part 2 uses:

```python
print(f"{num} is Even")
```

and:

```python
print(f"Sum of all numbers: {total}")
```

---

# ⚖️ Part 1 vs Part 2

| Feature                        | Part 1 | Part 2   |
| ------------------------------ | ------ | -------- |
| Pattern Generator              | ✅      | ✅        |
| Number Analyzer                | ✅      | ✅        |
| Even/Odd Detection             | ✅      | ✅        |
| Sum Calculation                | ✅      | ✅        |
| Menu System                    | ✅      | ✅        |
| Input Validation               | Basic  | Improved |
| `try-except`                   | ❌      | ✅        |
| Invalid numeric input handling | ❌      | ✅        |
| F-Strings                      | ❌      | ✅        |
| Beginner Practice              | ✅      | ✅        |
| Error Handling Practice        | ❌      | ✅        |

---

# 💼 Data Analyst Learning Connection

Although this is a basic Python project, it builds programming fundamentals that are useful for Data Analytics.

### Important concepts for Data Analytics:

```text
Input
 ↓
Validation
 ↓
Processing
 ↓
Condition Checking
 ↓
Calculation
 ↓
Output
```

This same basic thinking is later used in:

```text
Python
   ↓
NumPy
   ↓
Pandas
   ↓
Data Cleaning
   ↓
Data Analysis
   ↓
Visualization
   ↓
Business Insights
```

For example, checking whether a number is even or odd is a simple example of **conditional logic**, while calculating a total is basic **aggregation logic**.

---

# 🚀 Future Improvements

This project can be extended with:

* 🔢 Prime number checker
* 🔢 Factorial calculator
* 📊 Average calculation
* 📈 Minimum and maximum number
* 🔢 Positive/negative number analysis
* 📋 Count of Even and Odd numbers
* 🔢 Multiplication table generator
* ⭐ Multiple pattern types
* 📊 Statistical summary
* 💾 Save results to a text/CSV file
* 🐼 Analyze the generated results using Pandas
* 📊 Create charts using Matplotlib

---

# ▶️ How to Run

## Step 1 — Install Python

Make sure Python is installed on your computer.

Check:

```bash
python --version
```

or:

```bash
py --version
```

---

## Step 2 — Open the Project Folder

Open the folder containing the Python file.

Example:

```text
Pattern-Generator-and-Number-Analyzer
```

---

## Step 3 — Open Terminal

Inside the project folder, open:

```text
PowerShell
```

or:

```text
Command Prompt
```

---

## Step 4 — Run the Program

```bash
python "Pattern Generator and Number Analyzer.py"
```

If your Python installation requires `py`:

```bash
py "Pattern Generator and Number Analyzer.py"
```

---

# 📁 Recommended GitHub Repository Structure

```text
Pattern-Generator-and-Number-Analyzer
│
├── Pattern Generator and Number Analyzer.py
├── README.md
│
└── Screenshots
    └── output.png
```

---

# 🎓 Learning Outcomes

After completing this project, you practice:

* ✅ Python syntax
* ✅ Functions
* ✅ User input
* ✅ Integer conversion
* ✅ Conditional statements
* ✅ `for` loops
* ✅ `while` loops
* ✅ `range()`
* ✅ Modulus operator
* ✅ String manipulation
* ✅ Error handling
* ✅ Menu-driven applications
* ✅ Basic problem-solving
* ✅ Program flow control

---

# 📊 Skills Demonstrated

```text
Python
├── Variables
├── Input / Output
├── Data Types
├── Type Conversion
├── Conditions
├── Loops
├── Functions
├── Exception Handling
├── String Formatting
└── Problem Solving
```

---

# 🌟 Project Highlights

* 🐍 Beginner-friendly Python project
* ⭐ Pattern generation using loops
* 🔢 Even/Odd number analysis
* ➕ Range sum calculation
* 📋 Interactive menu
* 🛡️ Exception handling in Part 2
* 🔄 Continuous program execution
* ❌ Invalid input handling
* 🧠 Strong Python fundamentals practice

---

# 📌 Key Difference Between Both Versions

### Part 1

```text
User Input
    ↓
int()
    ↓
Processing
```

If invalid numeric input is entered, the program can produce an error.

### Part 2

```text
User Input
    ↓
try
    ↓
int()
    ↓
Processing
    ↓
Output

Invalid Input
    ↓
except ValueError
    ↓
Friendly Error Message
```

Therefore, **Part 2 demonstrates a more robust approach to handling user input**.

---

# 🏁 Conclusion

The **Pattern Generator and Number Analyzer** project is a practical Python fundamentals project that combines pattern generation, number analysis, calculations, menu-driven programming, and exception handling.

The first version focuses on understanding basic Python logic, while the second version improves the application by introducing `try-except` and safer input handling.

This project provides a strong foundation for moving toward more advanced Python topics such as:

```text
Python Fundamentals
        ↓
Functions & Logic
        ↓
Exception Handling
        ↓
NumPy
        ↓
Pandas
        ↓
Data Cleaning
        ↓
Data Analysis
        ↓
Matplotlib / Seaborn
        ↓
Real-World Data Analytics
```

---

## 👨‍💻 Author

**Hardik Kumawat**

### Project Type

`Python Beginner Project`

### Status

`Completed ✅`

### Focus

`Python Fundamentals • Logic Building • Exception Handling • Problem Solving`

---

⭐ If you found this project useful, consider giving the repository a **Star ⭐**.
