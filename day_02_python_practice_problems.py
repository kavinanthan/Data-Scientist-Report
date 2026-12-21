"""
Day 02 - Python Coding Practice
Topic: Matrix - Row and Column Problems
20 practice problems with solutions.
"""

matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
]

# Problem 1: Print the matrix row by row.
print("1. Matrix:")
for row in matrix:
    print("   ", row)

# Problem 2: Number of rows and columns.
rows = len(matrix)
cols = len(matrix[0])
print("2. Rows:", rows, "| Columns:", cols)

# Problem 3: Access a single element (row 1, column 2).
print("3. Element [1][2]:", matrix[1][2])

# Problem 4: Print each row separately.
for i, row in enumerate(matrix):
    print(f"4. Row {i}: {row}")

# Problem 5: Print each column separately.
for j in range(cols):
    column = [matrix[i][j] for i in range(rows)]
    print(f"5. Column {j}: {column}")

# Problem 6: Sum of each row.
for i, row in enumerate(matrix):
    print(f"6. Sum of row {i}: {sum(row)}")

# Problem 7: Sum of each column.
for j in range(cols):
    print(f"7. Sum of column {j}: {sum(matrix[i][j] for i in range(rows))}")

# Problem 8: Sum of all elements.
total = sum(sum(row) for row in matrix)
print("8. Total sum:", total)

# Problem 9: Largest and smallest element.
flat = [value for row in matrix for value in row]
print("9. Largest:", max(flat), "| Smallest:", min(flat))

# Problem 10: Main diagonal elements and their sum.
diagonal = [matrix[i][i] for i in range(rows)]
print("10. Main diagonal:", diagonal, "| Sum:", sum(diagonal))

# Problem 11: Anti-diagonal elements and their sum.
anti = [matrix[i][cols - 1 - i] for i in range(rows)]
print("11. Anti-diagonal:", anti, "| Sum:", sum(anti))

# Problem 12: Transpose of the matrix (rows become columns).
transpose = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
print("12. Transpose:")
for row in transpose:
    print("    ", row)

# Problem 13: Add two matrices.
matrix_b = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
added = [[matrix[i][j] + matrix_b[i][j] for j in range(cols)] for i in range(rows)]
print("13. Matrix addition:")
for row in added:
    print("    ", row)

# Problem 14: Multiply every element by a number (scalar multiplication).
multiplied = [[value * 2 for value in row] for row in matrix]
print("14. Multiplied by 2:")
for row in multiplied:
    print("    ", row)

# Problem 15: Search for an element and print its position.
target = 50
found = None
for i in range(rows):
    for j in range(cols):
        if matrix[i][j] == target:
            found = (i, j)
print("15. Position of", target, ":", found)

# Problem 16: Count even and odd numbers.
even = sum(1 for value in flat if value % 2 == 0)
odd = len(flat) - even
print("16. Even:", even, "| Odd:", odd)

# Problem 17: Row with the maximum sum.
row_sums = [sum(row) for row in matrix]
print("17. Row with max sum:", row_sums.index(max(row_sums)), "| Sum:", max(row_sums))

# Problem 18: Column with the minimum sum.
col_sums = [sum(matrix[i][j] for i in range(rows)) for j in range(cols)]
print("18. Column with min sum:", col_sums.index(min(col_sums)), "| Sum:", min(col_sums))

# Problem 19: Boundary elements sum (first/last row and column).
boundary = 0
for i in range(rows):
    for j in range(cols):
        if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
            boundary += matrix[i][j]
print("19. Boundary sum:", boundary)

# Problem 20: Check whether the matrix is symmetric (matrix == transpose).
print("20. Is symmetric:", matrix == transpose)
symmetric = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
sym_transpose = [[symmetric[i][j] for i in range(3)] for j in range(3)]
print("    Example symmetric matrix check:", symmetric == sym_transpose)
