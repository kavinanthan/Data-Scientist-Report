# Day 04 — NumPy 1D, 2D, 3D Arrays (Google Meet Discussion)

## Topics
- 1D arrays: creation, indexing, slicing, sum, mean, max/min
- 2D arrays: rows, columns, axis operations, transpose, reshape
- 3D arrays: blocks, element access, axis sums

## Key Concepts
- shape: size of each dimension, e.g. (3, 4) means 3 rows, 4 columns
- ndim: number of dimensions — 1D = 1, 2D = 2, 3D = 3
- size: total number of elements
- Indexing: arr[index] for 1D, arr[row, col] for 2D, arr[block, row, col] for 3D
- Slicing: arr[start:stop] for 1D, arr[:, col] for a full column in 2D
- axis=0: operations down the rows (column-wise result)
- axis=1: operations across the columns (row-wise result)
- Transpose (.T): rows become columns
- Reshape: same elements, new shape — total size must match

## Problems Covered (20)
1. Create 1D array
2. Array shape
3. Array ndim
4. Array size
5. Access 1D element
6. Slice 1D array
7. Sum of 1D array
8. Mean of 1D array
9. Max and min of 1D array
10. Create 2D array
11. Access 2D element
12. Get a row
13. Get a column
14. Row sums (axis=1)
15. Column sums (axis=0)
16. Transpose 2D array
17. Reshape array
18. Create 3D array
19. Access 3D element
20. Sum along an axis in 3D

## Discussion Questions
1. List vs NumPy array — why is NumPy faster for data work?
2. What does shape (2, 3, 4) mean in a 3D array?
3. axis=0 vs axis=1 — which one gives row sums?
4. Why does reshape fail if total elements do not match?
5. Where are 2D and 3D arrays used in data science (tables, images)?
6. Negative indexing — how does arr[-1] work in 1D, 2D, 3D?
