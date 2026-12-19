# Creating dictionary
print("========CREATING DICTIONARY=========")
students = {
    "name": "Awais",
    "age": 25,
    "course": "Python"
}

print(students)
print("Name:", students["name"])
print("Age:", students["age"])
print("Course:", students.get("course", "Not found"))
print("City:", students.get("city", "Not found"))

# add new key-value pair
print("======ADD NEW KEY VALUE PAIR=========")
students["city"] = "Sargodha"
print("City:", students.get("city", "Not found"))

# update exiting key-pair value
print("=========UPDATE EXITING KEY-VALUE PAIR=========")
students["age"] = 26
print("Age:", students.get("age", "Not found"))

# remove key-value pair from dictionary
print("=========REMOVE KEY-VALUE PAIR FROM DICTIONARY=========")
students.pop("course")
print("Course:", students.get("course", "Not found"))

