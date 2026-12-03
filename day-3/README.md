# Day 3 - Python User Input, Type Conversion & If-Else

In this lesson, you will learn how to take input from users, convert data types, perform calculations, and make decisions using Python conditions.

You will also build a practical **Student Grade Checker** project.

## Video

[Watch Day 3 - User Input, Type Conversion & If-Else](VIDEO_LINK_HERE)

## What You Will Learn

- Taking user input with `input()`
- Understanding why `input()` returns a string
- Converting data types using `int()` and `float()`
- Python arithmetic operators
- Python comparison operators
- Difference between `=` and `==`
- Using `if`, `elif`, and `else`
- Understanding Python indentation
- Using `and` and `or` in conditions
- Building a Student Grade Checker

## Project Files

| File                       | Description                         |
| -------------------------- | ----------------------------------- |
| `input_basics.py`          | Taking input from users             |
| `type_conversion.py`       | Converting strings into numbers     |
| `operators.py`             | Arithmetic operators                |
| `if_else.py`               | Working with conditional statements |
| `student_grade_checker.py` | Student Grade Checker project       |

## Requirements

- Python 3.10 or newer
- Any Python code editor

No additional packages are required.

## Run the Project

Open your terminal inside the `day-3` folder.

Run the following commands:

```bash
python input_basics.py
```

To run other examples:

```bash
python type_conversion.py
python operators.py
python if_else.py
python student_grade_checker.py
```

## Mini Project: Student Grade Checker

This project asks the user to enter a student name and marks. It then checks the marks and displays the corresponding grade.

Example:

```text
Enter student name: Awais
Enter your marks (0-100): 85

===== STUDENT RESULT =====
Student Name: Awais
Marks: 85
Grade: A
==========================
```

## Practice Exercise

Create a Python program that:

1. Takes two numbers from the user.
2. Converts both values into integers.
3. Compares the two numbers.
4. Displays which number is greater.
5. Displays a message if both numbers are equal.

\<details> \<summary>Show Exercise Solution\</summary>

```python
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print(f"{num1} is greater.")
elif num2 > num1:
    print(f"{num2} is greater.")
else:
    print("Both numbers are equal.")
```

\</details>

## Course Navigation

- Previous Lesson: [Day 2 - Variables and Data Types](PREVIOUS_VIDEO_LINK_HERE)
- Next Lesson: [Day 4 - Python Loops](NEXT_VIDEO_LINK_HERE)
- Full Course Playlist: [Python Full Course for Beginners](PLAYLIST_LINK_HERE)

## Repository

[Python Full Course GitHub Repository](https://github.com/awais003/python-full-course)

Keep practicing and build something new every day!
