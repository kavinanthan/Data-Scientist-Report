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

# 4. Tuple methods
values = (10, 20, 10, 30, 10)
print("Count of 10:", values.count(10))
print("Index of 30:", values.index(30))

# Practice:
# 1. Create a set with five numbers and print it.
# 2. Find the common values in two sets using intersection().
# 3. Create a tuple of five fruits and print the last fruit.
