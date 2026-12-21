# Day02
matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
]

print("1. Matrix:")
for row in matrix:
    print("   ", row)

rows = len(matrix)
cols = len(matrix[0])
print("2. Rows:", rows, "| Columns:", cols)

print("3. Element [1][2]:", matrix[1][2])

for i, row in enumerate(matrix):
    print(f"4. Row {i}: {row}")

for j in range(cols):
    column = [matrix[i][j] for i in range(rows)]
    print(f"5. Column {j}: {column}")

for i, row in enumerate(matrix):
    print(f"6. Sum of row {i}: {sum(row)}")

for j in range(cols):
    print(f"7. Sum of column {j}: {sum(matrix[i][j] for i in range(rows))}")

total = sum(sum(row) for row in matrix)
print("8. Total sum:", total)

flat = [value for row in matrix for value in row]
print("9. Largest:", max(flat), "| Smallest:", min(flat))

diagonal = [matrix[i][i] for i in range(rows)]
print("10. Main diagonal:", diagonal, "| Sum:", sum(diagonal))

anti = [matrix[i][cols - 1 - i] for i in range(rows)]
print("11. Anti-diagonal:", anti, "| Sum:", sum(anti))

transpose = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
print("12. Transpose:")
for row in transpose:
    print("    ", row)

matrix_b = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
added = [[matrix[i][j] + matrix_b[i][j] for j in range(cols)] for i in range(rows)]
print("13. Matrix addition:")
for row in added:
    print("    ", row)

multiplied = [[value * 2 for value in row] for row in matrix]
print("14. Multiplied by 2:")
for row in multiplied:
    print("    ", row)

target = 50
found = None
for i in range(rows):
    for j in range(cols):
        if matrix[i][j] == target:
            found = (i, j)
print("15. Position of", target, ":", found)

even = sum(1 for value in flat if value % 2 == 0)
odd = len(flat) - even
print("16. Even:", even, "| Odd:", odd)

row_sums = [sum(row) for row in matrix]
print("17. Row with max sum:", row_sums.index(max(row_sums)), "| Sum:", max(row_sums))

col_sums = [sum(matrix[i][j] for i in range(rows)) for j in range(cols)]
print("18. Column with min sum:", col_sums.index(min(col_sums)), "| Sum:", min(col_sums))

boundary = 0
for i in range(rows):
    for j in range(cols):
        if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
            boundary += matrix[i][j]
print("19. Boundary sum:", boundary)

print("20. Is symmetric:", matrix == transpose)
symmetric = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
sym_transpose = [[symmetric[i][j] for i in range(3)] for j in range(3)]
print("    Example symmetric matrix check:", symmetric == sym_transpose)
