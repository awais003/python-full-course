print("=======STUDENT LISTS========")

students = ["Ali", "Ahmed", "Sara", "Ayesha"]

print(students)
print(students[0])
print(students[1])
print(students[2])
print(students[3])

print("=====LAST INDEXING======")
print(students[-1])
print(students[-2])

print("=======MULTIPLE DATA TYPES LIST=======")
data = ["Awais", 25, 86.5, True]

print(data)

# Mutable list
print("=========MUTABLE LISTS========")
students_list = ["Ali", "Ahmed", "Sara"]
students_list[0] = "Usaman"
print(students_list[0])

# APPEND ROWS IN LIST
print("=====APPEND NEW DATA IN LIST======")
students = ["Ali", "Ahmed"]
students.append("Sara")
print(students)

# REMOVE DATA FORM LIST
print("=======REMOVE DATA FROM LIST==========")
students = ["Ali", "Ahmed", "Sara"]
students.remove("Ahmed")
students.pop()
print(students)

# LENGTH FUNCTION
students = ["Ali", "Ahmed", "Sara", "Awais"]
print("======LENGTH FUNCTION=======")
print("Length:", len(students))