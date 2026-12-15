# union() or |

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

result = A.union(B)
print(result)

print(A|B)

# intersection() or &

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

result = A.intersection(B)
print(result)

print(A&B)

# difference() or -

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

result = A.difference(B)
print(result)

print(A-B)
print(B-A)

# symmetric_difference() or ^

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

result = A.symmetric_difference(B)
print(result)

print(A^B)

