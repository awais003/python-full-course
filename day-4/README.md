# Day 4 - Python Loops (For Loop, While Loop, Break & Continue)

In Day 4 of the Python Full Course, we learn how to repeat tasks using loops in Python.

We cover `for` loops, `while` loops, the `range()` function, and loop control statements like `break` and `continue`.

At the end of this lesson, we build a beginner-friendly **Number Guessing Game** using Python loops.

## 🎯 What You'll Learn

- Why loops are used in Python
- What is a `for` loop
- What is a `while` loop
- How to use the `range()` function
- Understanding loop iterations
- How to use the `break` statement
- How to use the `continue` statement
- How to build a Number Guessing Game

## 📁 Project Files

```text
Day-04-Loops/
│
├── without_loop.py
├── for_loop.py
├── while_loop.py
├── break_example.py
├── continue_example.py
└── number_guessing_game.py
```

## 1. Why Do We Need Loops?

Without loops, we need to write the same statement multiple times.

```python
print("Hello Python")
print("Hello Python")
print("Hello Python")
print("Hello Python")
print("Hello Python")
```

Loops allow us to repeat code without writing the same statement again and again.

## 2. For Loop

A `for` loop is used to iterate over a sequence of values.

```python
for i in range(5):
    print("Hello Python")
```

**Output:**

```text
Hello Python
Hello Python
Hello Python
Hello Python
Hello Python
```

## 3. Using range()

The `range()` function generates a sequence of numbers.

```python
for number in range(1, 6):
    print(number)
```

**Output:**

```text
1
2
3
4
5
```

The ending value is not included in the range.

### Using Step Value

```python
for number in range(2, 11, 2):
    print(number)
```

**Output:**

```text
2
4
6
8
10
```

## 4. While Loop

A `while` loop executes as long as its condition is `True`.

```python
number = 1

while number <= 5:
    print(number)
    number = number + 1
```

**Output:**

```text
1
2
3
4
5
```

**Important:** Always make sure your while loop has a condition that eventually becomes `False`. Otherwise, it may become an infinite loop.

## 5. Break Statement

The `break` statement immediately stops the loop.

```python
for