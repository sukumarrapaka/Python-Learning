
# Python Nested Lists

# 1. Creating a nested list
matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print("Matrix:", matrix)

# 2. Accessing elements
print("Element:", matrix[0][0])
print("Element:", matrix[1][2])

# 3. Modifying elements
matrix[1][1] = 500
print("Modified:", matrix)

# 4. Printing rows
for row in matrix:
    print(row)

# 5. Printing all elements
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()

# 6. Using range()
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(matrix[i][j], end=" ")
    print()

# 7. Adding a new row
matrix.append([100, 110, 120])
print("New row:", matrix)

# 8. Adding an element to a row
matrix[0].append(200)
print("New element:", matrix)

# 9. Slicing
print("First two rows:", matrix[:2])
print("First two elements of row 1:", matrix[1][:2])
