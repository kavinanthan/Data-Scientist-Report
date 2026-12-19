# Day 01 - Python Practice: Sets and Tuples

# 1. Set: stores unique values
numbers = {10, 20, 30, 20, 40}
print("Set:", numbers)
print("Number of unique values:", len(numbers))

# 2. Add an item to a set
numbers.add(50)
print("After adding 50:", numbers)

# 3. Tuple: ordered and immutable collection
fruits = ("Apple", "Banana", "Orange")
print("Tuple:", fruits)
print("First fruit:", fruits[0])
print("Number of fruits:", len(fruits))

values = (10, 20, 10, 30, 10)
print("Count of 10:", values.count(10))
print("Index of 30:", values.index(30))

numbers = (45, 12, 89, 34, 67, 23, 89, 12)
unique = tuple(set(numbers))
sorted_numbers = sorted(unique)
print("Original:", numbers)
print("Second smallest:", sorted_numbers[1])
print("Second largest:", sorted_numbers[-2])

numbers = (10, 20, 30, 10, 40, 20, 10, 50)

for num in set(numbers):
    print(num, "appears", numbers.count(num), "times")

matrix = (
    (10, 20, 30),
    (40, 50, 60),
    (70, 80, 90)
)

for row in matrix:
    print(row)

print("First row:", matrix[0])
print("Second column:", tuple(row[1] for row in matrix))
print("Diagonal:", tuple(matrix[i][i] for i in range(3)))

A = {10, 20, 30, 40, 50}
B = {30, 40, 50, 60, 70}

print("Union:", A | B)
print("Intersection:", A & B)
print("Difference A-B:", A - B)
print("Difference B-A:", B - A)
print("Symmetric Difference:", A ^ B)

numbers = [10, 20, 30, 10, 40, 20, 50, 30]

seen = set()
duplicates = set()

for num in numbers:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print("Unique values:", seen)
print("Duplicate values:", duplicates)

python_students = {"Arun", "Bala", "Kavin", "Ravi"}
java_students = {"Kavin", "Ravi", "Manoj", "Suresh"}

print("Both courses:", python_students & java_students)
print("Only Python:", python_students - java_students)
print("Only Java:", java_students - python_students)
print("All students:", python_students | java_students)

