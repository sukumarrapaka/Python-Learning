
# Python List Methods

# 1. append()
numbers = [10, 20, 30]
numbers.append(40)
print("Append:", numbers)

# 2. extend()
numbers = [10, 20]
numbers.extend([30, 40])
print("Extend:", numbers)

# 3. insert()
numbers = [10, 20, 40]
numbers.insert(2, 30)
print("Insert:", numbers)

# 4. remove()
numbers = [10, 20, 30, 20]
numbers.remove(20)
print("Remove:", numbers)

# 5. pop()
numbers = [10, 20, 30]
removed = numbers.pop()
print("Popped:", removed)
print("Pop:", numbers)

# 6. clear()
numbers = [10, 20, 30]
numbers.clear()
print("Clear:", numbers)

# 7. index()
numbers = [10, 20, 30, 40]
print("Index:", numbers.index(30))

# 8. count()
numbers = [10, 20, 10, 30, 10]
print("Count:", numbers.count(10))

# 9. sort()
numbers = [50, 10, 40, 20, 30]
numbers.sort()
print("Sort:", numbers)

# 10. reverse()
numbers = [10, 20, 30, 40]
numbers.reverse()
print("Reverse:", numbers)

# 11. copy()
original = [10, 20, 30]
new_list = original.copy()
new_list.append(40)
print("Original:", original)
print("Copy:", new_list)
