# Day01
numbers = {10, 20, 30, 20, 40}
print("1. Set:", numbers, "| Unique:", len(numbers))

numbers.add(50)
numbers.discard(10)
print("2. After add/remove:", numbers)

fruits = ("Apple", "Banana", "Orange", "Mango")
print("3. First:", fruits[0], "| Last:", fruits[-1], "| Total:", len(fruits))

values = (10, 20, 10, 30, 10)
print("4. Count of 10:", values.count(10), "| Index of 30:", values.index(30))

A = {10, 20, 30, 40, 50}
B = {30, 40, 50, 60, 70}
print("5. Union:", A | B)
print("   Intersection:", A & B)
print("   A-B:", A - B, "| B-A:", B - A)
print("   Symmetric difference:", A ^ B)

data = [10, 20, 30, 10, 40, 20, 50]
print("6. Unique values:", sorted(set(data)))

seen, duplicates = set(), set()
for num in data:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)
print("7. Duplicates:", duplicates)

numbers = (45, 12, 89, 34, 67, 23, 89, 12)
unique_sorted = sorted(set(numbers))
print("8. Second smallest:", unique_sorted[1], "| Second largest:", unique_sorted[-2])

numbers = (10, 20, 30, 10, 40, 20, 10, 50)
for num in sorted(set(numbers)):
    print(f"9. {num} appears {numbers.count(num)} times")

python_students = {"Arun", "Bala", "Kavin", "Ravi"}
java_students = {"Kavin", "Ravi", "Manoj", "Suresh"}
print("10. Both:", python_students & java_students)
print("    Only Python:", python_students - java_students)
print("    Only Java:", java_students - python_students)

print("11. {20,30} subset of A:", {20, 30}.issubset(A), "| A superset:", A.issuperset({20, 30}))

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
print("12. Common:", set(list1) & set(list2))

print("13. Only in first:", set(list1) - set(list2))

text = "data science"
print("14. Unique characters:", set(text.replace(" ", "")))

marks = (85, 90, 78, 88, 92)
first, second, *rest = marks
print("15. First:", first, "| Second:", second, "| Rest:", rest)
print("    Slice [1:4]:", marks[1:4])

print("16. Sum:", sum(marks), "| Average:", sum(marks) / len(marks),
      "| Max:", max(marks), "| Min:", min(marks))

items = ("pen", "pencil", "book")
items_list = list(items)
items_list[1] = "marker"
print("17. Updated tuple:", tuple(items_list))

print("18. Disjoint:", {1, 2, 3}.isdisjoint({4, 5, 6}))

given = {1, 2, 4, 5, 7, 9, 10}
print("19. Missing:", set(range(1, 11)) - given)

names = ("Arun", "Bala", "Kavin")
scores = (85, 90, 95)
result = tuple(zip(names, scores))
print("20. Result:", result)
print("    Top scorer:", max(result, key=lambda x: x[1]))
