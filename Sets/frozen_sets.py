
# =====================================
# FROZEN SETS IN PYTHON
# =====================================

# 1. Creating a Frozen Set

numbers = frozenset([10, 20, 30, 40])

print("Frozen Set:", numbers)
print("Type:", type(numbers))


# 2. Creating an Empty Frozen Set

empty_set = frozenset()

print("Empty Frozen Set:", empty_set)


# 3. Frozen Set is Immutable

# numbers.add(50)
# AttributeError occurs because frozen sets
# do not support modification.


# 4. Union Operation

A = frozenset([10, 20, 30])
B = frozenset([30, 40, 50])

print("Union:", A.union(B))


# 5. Intersection Operation

print("Intersection:", A.intersection(B))


# 6. Difference Operation

print("Difference:", A.difference(B))


# 7. Symmetric Difference

print("Symmetric Difference:", A.symmetric_difference(B))


# 8. Subset Checking

permissions = frozenset(["read", "write", "execute"])
user_permissions = frozenset(["read", "write"])

print("Is Subset:", user_permissions.issubset(permissions))


# 9. Using Frozen Set as a Dictionary Key

data = {
    frozenset([1, 2]): "Group A",
    frozenset([3, 4]): "Group B"
}

print("Dictionary:", data)
