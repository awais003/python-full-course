# Day 5 - Python Lists & Tuples

In Day 5 of the Python Full Course, we learn how to store and manage multiple values using Lists and Tuples.

We'll explore list indexing, updating items, adding and removing elements, and understand the difference between Lists and Tuples.

At the end of this lesson, we'll build a practical **To-Do List App** using Python.

## 🎯 What You'll Learn

- What are Python Lists?
- How to create a List
- Accessing items using indexing
- Positive and negative indexing
- Updating list items
- Adding items using `append()`
- Removing items using `remove()` and `pop()`
- Checking list length using `len()`
- What are Python Tuples?
- Difference between Lists and Tuples
- Build a To-Do List App

## 📁 Project Files

```text
Day-05-Lists-Tuples/
│
├── list_basics.py
├── list_indexing.py
├── list_methods.py
├── tuple_basics.py
└── todo_list.py
```

## 1. Why Do We Need Lists?

Without lists, we might need separate variables to store multiple values.

```python
student1 = "Ali"
student2 = "Ahmed"
student3 = "Sara"
student4 = "Ayesha"

print(student1)
print(student2)
print(student3)
print(student4)
```

Lists allow us to store multiple values in a single variable.

## 2. Creating a List

Lists are created using square brackets `[]`.

```python
students = ["Ali", "Ahmed", "Sara", "Ayesha"]

print(students)
```

**Output:**

```text
['Ali', 'Ahmed', 'Sara', 'Ayesha']
```

### Lists with Different Data Types

A Python list can contain different data types.

```python
data = ["Awais", 25, 85.5, True]

print(data)
```

**Output:**

```text
['Awais', 25, 85.5, True]
```

## 3. Accessing List Items

List indexing starts from `0`.

```python
students = ["Ali", "Ahmed", "Sara", "Ayesha"]

print(students[0])
print(students[1])
print(students[2])
print(students[3])
```

**Output:**

```text
Ali
Ahmed
Sara
Ayesha
```

### Negative Indexing

Negative indexing allows us to access items from the end of a list.

```python
students = ["Ali", "Ahmed", "Sara", "Ayesha"]

print(students[-1])
print(students[-2])
```

**Output:**

```text
Ayesha
Sara
```

## 4. Updating List Items

Lists are mutable, which means we can change their items after creating them.

```python
students = ["Ali", "Ahmed", "Sara"]

students[1] = "Usman"

print(students)
```

**Output:**

```text
['Ali', 'Usman', 'Sara']
```

## 5. Adding Items to a List

Use the `append()` method to add a new item at the end of a list.

```python
students = ["Ali", "Ahmed"]

students.append("Sara")

print(students)
```

**Output:**

```text
['Ali', 'Ahmed', 'Sara']
```

## 6. Removing Items from a List

### Using remove()

The `remove()` method removes a specific value from a list.

```python
students = ["Ali", "Ahmed", "Sara"]

students.remove("Ahmed")

print(students)
```

**Output:**

```text
['Ali', 'Sara']
```

### Using pop()

The `pop()` method removes and returns an item. By default, it removes the last item.

```python
students = ["Ali", "Ahmed", "Sara"]

students.pop()

print(students)
```

**Output:**

```text
['Ali', 'Ahmed']
```

## 7. Finding the Length of a List

Use the `len()` function to find the total number of items in a list.

```python
students = ["Ali", "Ahmed", "Sara"]

print(len(students))
```

**Output:**

```text
3
```

## 8. What Is a Tuple?

A Tuple is another Python collection data type that allows us to store multiple values.

Tuples are created using round brackets `()`.

```python
colors = ("Red", "Green", "Blue")

print(colors)
```

**Output:**

```text
('Red', 'Green', 'Blue')
```

### Accessing Tuple Items

Just like lists, we can access tuple items using indexing.

```python
colors = ("Red", "Green", "Blue")

print(colors[0])
print(colors[1])
print(colors[-1])
```

**Output:**

```text
Red
Green
Blue
```

### Tuples Are Immutable

Tuples are immutable, which means their existing items cannot be changed after creation.

The following code raises a `TypeError`:

```python
colors = ("Red", "Green", "Blue")

colors[0] = "Yellow"
```

## 9. Difference Between Lists and Tuples

| Lists | Tuples |
|---|---|
| Use square brackets `[]` | Use round brackets `()` |
| Mutable | Immutable |
| Items can be changed | Existing items cannot be changed |

## 10. Mini Project - To-Do List App

In this project, we'll build a simple To-Do List application using Python Lists.

The application allows users to:

- Add new tasks
- View all tasks
- Remove tasks
- Exit the application

**File:** `todo_list.py`

```python
# To-Do List App

tasks = []

while True:

    print("\n===== TO-DO LIST APP =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        task = input("Enter your task: ")
        tasks.append(task)

        print("Task added successfully!")

    elif choice == "2":

        if len(tasks) == 0:
            print("Your task list is empty.")

        else:
            print("\nYour Tasks:")

            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == "3":

        if len(tasks) == 0:
            print("No tasks available to remove.")

        else:
            print("\nYour Tasks:")

            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

            task_number = int(input("Enter task number to remove: "))

            if task_number >= 1 and task_number <= len(tasks):

                removed_task = tasks.pop(task_number - 1)

                print(f"Removed: {removed_task}")

            else:
                print("Invalid task number!")

    elif choice == "4":

        print("Thank you for using To-Do List App!")
        break

    else:
        print("Invalid option! Please try again.")
```

### Sample Output

```text
===== TO-DO LIST APP =====
1. Add Task
2. View Tasks
3. Remove Task
4. Exit

Choose an option: 1
Enter your task: Learn Python
Task added successfully!

Choose an option: 1
Enter your task: Practice coding
Task added successfully!

Choose an option: 2

Your Tasks:
1. Learn Python
2. Practice coding

Choose an option: 3

Your Tasks:
1. Learn Python
2. Practice coding

Enter task number to remove: 1
Removed: Learn Python

Choose an option: 2

Your Tasks:
1. Practice coding

Choose an option: 4
Thank you for using To-Do List App!
```

**Important Note:** Tasks are stored in memory, so they will disappear when the program exits. We'll explore saving data in files in a later lesson.

## ▶️ How to Run the Programs

Make sure Python is installed on your computer.

Open the terminal inside the project folder and run:

```bash
python list_basics.py
python list_indexing.py
python list_methods.py
python tuple_basics.py
python todo_list.py
```

## 🧠 Practice Challenge

Create a Python program that manages your five favorite movies.

Your program should:

1. Create a list containing five favorite movies.
2. Print all movies.
3. Add one new movie using `append()`.
4. Remove one movie using `remove()`.
5. Display the total number of movies using `len()`.

### Challenge Starter Code

```python
# Practice Challenge:
# Create a list of five favorite movies.
# Print all movies.
# Add one new movie using append().
# Remove one movie using remove().
# Display the total number of movies using len().
```

### Challenge Solution

Try solving the challenge yourself before checking the solution.

```python
movies = [
    "Inception",
    "Interstellar",
    "The Dark Knight",
    "Avatar",
    "Titanic"
]

print("Favorite Movies:", movies)

movies.append("The Matrix")
print("After adding a movie:", movies)

movies.remove("Titanic")
print("After removing a movie:", movies)

print("Total Movies:", len(movies))
```

## 📚 Previous & Next Lessons

- **Previous Lesson:** Day 4 - Python Loops (For & While)
- **Next Lesson:** Day 6 - Python Dictionaries & Sets

## 💻 GitHub Repository

[Python Full Course - GitHub](https://github.com/awais003/python-full-course)

---

If you find this lesson helpful, don't forget to ⭐ star the repository and subscribe to **Awais CodeLab** for more Python tutorials and practical coding projects.

#Python #PythonForBeginners #PythonFullCourse