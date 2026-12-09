
# Python List Copying

import copy

# 1. Assignment (Aliasing)
original = [10, 20, 30]
new_list = original

new_list[0] = 100

print("Original:", original)
print("New List:", new_list)

# 2. Checking object identity
a = [10, 20, 30]
b = a

print(a is b)

# 3. Shallow Copy using copy()
original = [10, 20, 30]
new_list = original.copy()

new_list[0] = 100

print("Original:", original)
print("Shallow Copy:", new_list)

# 4. Shallow Copy using slicing
a = [10, 20, 30]
b = a[:]

print("Slicing Copy:", b)

# 5. Shallow Copy using list()
a = [10, 20, 30]
b = list(a)

print("List Constructor Copy:", b)

# 6. Shallow Copy with nested lists
original = [[10, 20], [30, 40]]
new_list = original.copy()

new_list[0][0] = 100

print("Original:", original)
print("Shallow Copy:", new_list)

# 7. Deep Copy
original = [[10, 20], [30, 40]]
new_list = copy.deepcopy(original)

new_list[0][0] = 100

print("Original:", original)
print("Deep Copy:", new_list)

# 8. List multiplication issue
matrix = [[0] * 3] * 3
matrix[0][0] = 100

print("Repeated References:", matrix)

# 9. Correct way to create a matrix
matrix = [[0] * 3 for _ in range(3)]
matrix[0][0] = 100

print("Independent Rows:", matrix)
