# Day 6 - Python Dictionaries & Sets

In Day 6 of the Python Full Course, we learn how to store and manage data using Python Dictionaries and Sets.

We'll explore key-value pairs, accessing and updating dictionary values, useful dictionary methods, and how Sets store unique values.

At the end of this lesson, we'll build a practical **Contact Book App** using Python Dictionaries.

## 🎯 What You'll Learn

- What are Python Dictionaries?
- Creating Dictionaries
- Understanding Key-Value Pairs
- Accessing Values using Keys
- Using the `get()` method
- Adding and Updating Dictionary Items
- Removing Items using `pop()`
- Dictionary Methods: `keys()`, `values()`, and `items()`
- What are Python Sets?
- Understanding Unique Values
- Adding and Removing Set Items
- Set Union and Intersection
- Build a Contact Book App

## 📁 Project Files

```text
Day-06-Dictionaries-Sets/
│
├── dictionary_basics.py
├── dictionary_access.py
├── dictionary_methods.py
├── set_basics.py
└── contact_book.py
```

## 1. Creating a Dictionary

A Dictionary stores data in key-value pairs and uses curly brackets `{}`.

```python
student = {
    "name": "Awais",
    "age": 25,
    "course": "Python"
}

print(student)
```

**Output:**

```text
{'name': 'Awais', 'age': 25, 'course': 'Python'}
```

In this example:

- `name`, `age`, and `course` are keys.
- `Awais`, `25`, and `Python` are their values.

## 2. Accessing Dictionary Values

We can access dictionary values using their keys.

```python
student = {
    "name": "Awais",
    "age": 25,
    "course": "Python"
}

print(student["name"])
print(student["age"])
```

**Output:**

```text
Awais
25
```

### Using get()

The `get()` method allows us to access values without raising a `KeyError` when a key is missing.

```python
print(student.get("name"))
print(student.get("city", "Not found"))
```

**Output:**

```text
Awais
Not found
```

## 3. Adding and Updating Dictionary Values

We can add new key-value pairs and update existing values.

```python
student = {
    "name": "Awais",
    "age": 25
}

# Add a new key-value pair
student["city"] = "Sargodha"

# Update an existing value
student["age"] = 26

print(student)
```

**Output:**

```text
{'name': 'Awais', 'age': 26, 'city': 'Sargodha'}
```

## 4. Removing Dictionary Items

Use the `pop()` method to remove a specific key and its value.

```python
student = {
    "name": "Awais",
    "age": 25,
    "course": "Python"
}

student.pop("age")

print(student)
```

**Output:**

```text
{'name': 'Awais', 'course': 'Python'}
```

## 5. Useful Dictionary Methods

Python provides useful methods to access dictionary data.

```python
student = {
    "name": "Awais",
    "age": 25,
    "course": "Python"
}

print(student.keys())
print(student.values())
print(student.items())
```

- `keys()` returns the dictionary keys.
- `values()` returns the dictionary values.
- `items()` returns key-value pairs.

## 6. What Are Sets?

A Set is a collection that stores unique values. Duplicate values are automatically removed.

Sets are created using curly brackets `{}`.

```python
numbers = {1, 2, 3, 2, 1, 4}

print(numbers)
```

**Output (order may vary):**

```text
{1, 2, 3, 4}
```

**Important:** Sets are unordered collections and do not support indexing.

## 7. Adding and Removing Set Items

### Using add()

```python
numbers = {10, 20, 30}

numbers.add(40)

print(numbers)
```

**Output (order may vary):**

```text
{10, 20, 30, 40}
```

### Using remove()

```python
numbers = {10, 20, 30, 40}

numbers.remove(20)

print(numbers)
```

**Output (order may vary):**

```text
{10, 30, 40}
```

## 8. Set Operations

### Union

Union combines the unique values from both sets.

```python
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print(set_a.union(set_b))
```

**Output (order may vary):**

```text
{1, 2, 3, 4, 5, 6}
```

### Intersection

Intersection returns only the values that are common in both sets.

```python
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print(set_a.intersection(set_b))
```

**Output:**

```text
{3, 4}
```

## 9. Mini Project - Contact Book App

In this project, we'll build a simple Contact Book application using Python Dictionaries.

The application allows users to:

- Add new contacts
- View saved contacts
- Search for a contact
- Delete a contact
- Exit the application

**File:** `contact_book.py`

```python
# Contact Book App

contacts = {}

while True:

    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        name = input("Enter contact name: ")
        phone = input("Enter phone number: ")

        contacts[name] = phone

        print("Contact added successfully!")

    elif choice == "2":

        if len(contacts) == 0:
            print("No contacts available.")

        else:
            print("\nSaved Contacts:")

            for name, phone in contacts.items():
                print(f"Name: {name} | Phone: {phone}")

    elif choice == "3":

        name = input("Enter name to search: ")

        if name in contacts:
            print(f"Name: {name}")
            print(f"Phone: {contacts[name]}")

        else:
            print("Contact not found!")

    elif choice == "4":

        name = input("Enter name to delete: ")

        if name in contacts:
            contacts.pop(name)
            print("Contact deleted successfully!")

        else:
            print("Contact not found!")

    elif choice == "5":

        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid option! Please try again.")
```

### Sample Output

```text
===== CONTACT BOOK =====
1. Add Contact
2. View Contacts
3. Search Contact
4. Delete Contact
5. Exit

Choose an option: 1
Enter contact name: Ali
Enter phone number: 03001234567
Contact added successfully!

Choose an option: 1
Enter contact name: Ahmed
Enter phone number: 03111234567
Contact added successfully!

Choose an option: 2

Saved Contacts:
Name: Ali | Phone: 03001234567
Name: Ahmed | Phone: 03111234567

Choose an option: 3
Enter name to search: Ali
Name: Ali
Phone: 03001234567

Choose an option: 4
Enter name to delete: Ahmed
Contact deleted successfully!

Choose an option: 5
Thank you for using Contact Book!
```

**Important Note:** Contacts are stored in memory, so they disappear when the program exits. We'll learn how to save data permanently in a later lesson.

## ▶️ How to Run the Programs

Make sure Python is installed on your computer.

Open the terminal inside the project folder and run:

```bash
python dictionary_basics.py
python dictionary_access.py
python dictionary_methods.py
python set_basics.py
python contact_book.py
```

## 🧠 Practice Challenge

Create a Python dictionary containing three products and their prices.

Your program should:

1. Create a dictionary with three products and their prices.
2. Add one new product.
3. Update the price of an existing product.
4. Print all products and their prices using a loop.

### Challenge Starter Code

```python
# Practice Challenge:
# Create a dictionary containing three products and their prices.
# Add one new product to the dictionary.
# Update the price of an existing product.
# Print all products and their prices using a loop.
```

### Challenge Solution

Try solving the challenge yourself before checking the solution.

```python
products = {
    "Laptop": 150000,
    "Mouse": 1500,
    "Keyboard": 3000
}

# Add a new product
products["Monitor"] = 25000

# Update an existing product price
products["Mouse"] = 1800

# Display all products and prices
for name, price in products.items():
    print(f"{name}: Rs. {price}")
```

## 📚 Previous & Next Lessons

- **Previous Lesson:** Day 5 - Python Lists & Tuples
- **Next Lesson:** Day 7 - Python Functions

## 🎥 Complete Course Playlist

[Watch the Python Full Course](PLAYLIST_LINK_HERE)

## 💻 GitHub Repository

[Python Full Course - GitHub](https://github.com/awais003/python-full-course)

---

If you find this lesson helpful, don't forget to ⭐ star the repository and subscribe to **Awais CodeLab** for more Python tutorials and practical coding projects.

#Python #PythonForBeginners #PythonFullCourse