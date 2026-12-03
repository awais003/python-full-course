# Student Grade Checker

name = input("Enter your name:")
marks = input("Enter your marks:")
marks = int(marks)

print("\n======STUDENT RESULT========")
print(f"Student Name: {name}")
print(f"Student Marks: {marks}")

if marks < 0 or marks > 100:
    print("Invalid marks! Enter marks between 0 and 100")
elif marks >= 90:
    print("A+ Grade")
elif marks >= 80:
    print("A Grade")
elif marks >= 70:
    print("B Grade")
elif marks >= 60:
    print("C Grade")
elif marks >= 50:
    print("D Grade")
else:
    print("F Grade")

print("=======END========")
