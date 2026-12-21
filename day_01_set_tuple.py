"""
Day 01 - Python Coding Practice
Topic: Sets and Tuples
20 practice problems with solutions.
"""

# Problem 1: Create a set and count unique values.
numbers = {10, 20, 30, 20, 40}
print("1. Set:", numbers, "| Unique:", len(numbers))

# Problem 2: Add and remove elements from a set.
numbers.add(50)
numbers.discard(10)
print("2. After add/remove:", numbers)

# Problem 3: Create a tuple and access elements.
fruits = ("Apple", "Banana", "Orange", "Mango")
print("3. First:", fruits[0], "| Last:", fruits[-1], "| Total:", len(fruits))

# Problem 4: Count occurrences and find index in a tuple.
values = (10, 20, 10, 30, 10)
print("4. Count of 10:", values.count(10), "| Index of 30:", values.index(30))

# Problem 5: Union, intersection, difference, symmetric difference.
A = {10, 20, 30, 40, 50}
B = {30, 40, 50, 60, 70}
print("5. Union:", A | B)
print("   Intersection:", A & B)
print("   A-B:", A - B, "| B-A:", B - A)
print("   Symmetric difference:", A ^ B)

# Problem 6: Remove duplicates from a list using a set.
data = [10, 20, 30, 10, 40, 20, 50]
print("6. Unique values:", sorted(set(data)))

# Problem 7: Find duplicate values in a list.
seen, duplicates = set(), set()
for num in data:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)
print("7. Duplicates:", duplicates)

# Problem 8: Second smallest and second largest in a tuple.
numbers = (45, 12, 89, 34, 67, 23, 89, 12)
unique_sorted = sorted(set(numbers))
print("8. Second smallest:", unique_sorted[1], "| Second largest:", unique_sorted[-2])

# Problem 9: Frequency of each value in a tuple.
numbers = (10, 20, 30, 10, 40, 20, 10, 50)
for num in sorted(set(numbers)):
    print(f"9. {num} appears {numbers.count(num)} times")

# Problem 10: Students in both courses / only one course.
python_students = {"Arun", "Bala", "Kavin", "Ravi"}
java_students = {"Kavin", "Ravi", "Manoj", "Suresh"}
print("10. Both:", python_students & java_students)
print("    Only Python:", python_students - java_students)
print("    Only Java:", java_students - python_students)

# Problem 11: Check subset and superset.
print("11. {20,30} subset of A:", {20, 30}.issubset(A), "| A superset:", A.issuperset({20, 30}))

# Problem 12: Common elements of two lists using sets.
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
print("12. Common:", set(list1) & set(list2))

# Problem 13: Elements in first list but not in second.
print("13. Only in first:", set(list1) - set(list2))

# Problem 14: Unique characters in a string.
text = "data science"
print("14. Unique characters:", set(text.replace(" ", "")))

# Problem 15: Tuple slicing and unpacking.
marks = (85, 90, 78, 88, 92)
first, second, *rest = marks
print("15. First:", first, "| Second:", second, "| Rest:", rest)
print("    Slice [1:4]:", marks[1:4])

# Problem 16: Sum, average, max, min of a tuple.
print("16. Sum:", sum(marks), "| Average:", sum(marks) / len(marks),
      "| Max:", max(marks), "| Min:", min(marks))

# Problem 17: Convert tuple to list, update, convert back.
items = ("pen", "pencil", "book")
items_list = list(items)
items_list[1] = "marker"
print("17. Updated tuple:", tuple(items_list))

# Problem 18: Check whether two sets have no common elements.
print("18. Disjoint:", {1, 2, 3}.isdisjoint({4, 5, 6}))

# Problem 19: Missing numbers from 1 to 10.
given = {1, 2, 4, 5, 7, 9, 10}
print("19. Missing:", set(range(1, 11)) - given)

# Problem 20: Pair names and marks using zip, store as tuple of tuples.
names = ("Arun", "Bala", "Kavin")
scores = (85, 90, 95)
result = tuple(zip(names, scores))
print("20. Result:", result)
print("    Top scorer:", max(result, key=lambda x: x[1]))
