# Creating Sets
print("==========CREATING SET=========")
numbers = {1, 2, 3, 5, 2, 3}
print(numbers)

# Adding new value
print("=========ADD NEW VALUE========")
numbers.add(40)
print(numbers)

# Remove value 
print("=======REMOVE VALUE=======")
numbers.remove(1)
print(numbers)

# operations union and intersaction
print("========UNION AND INTERSECTION=========")
set_a = {1, 5, 3, 1, 5}
set_b = {9, 3, 5, 5, 9}
print("Union:", set_a.union(set_b))
print("Intersection:", set_a.intersection(set_b))