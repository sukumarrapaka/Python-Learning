
# Python List Operations

# 1. Concatenation
a = [10, 20, 30]
b = [40, 50, 60]

print("Concatenation:", a + b)

# 2. Repetition
numbers = [1, 2, 3]
print("Repetition:", numbers * 3)

# 3. Membership
fruits = ["Apple", "Banana", "Mango"]

print("Apple exists:", "Apple" in fruits)
print("Orange exists:", "Orange" not in fruits)

# 4. Length
print("Length:", len(fruits))

# 5. Iteration
for fruit in fruits:
    print(fruit)

# 6. While loop
i = 0
while i < len(fruits):
    print(fruits[i])
    i += 1

# 7. Comparison
x = [10, 20, 30]
y = [10, 20, 30]

print("Equal:", x == y)

# 8. Minimum, Maximum and Sum
values = [40, 10, 80, 20, 60]

print("Minimum:", min(values))
print("Maximum:", max(values))
print("Sum:", sum(values))

# 9. Sorted
print("Sorted:", sorted(values))

# 10. Unpacking
data = [100, 200, 300]

a, b, c = data

print(a, b, c)

# 11. Extended unpacking
numbers = [10, 20, 30, 40, 50]

first, *middle, last = numbers

print("First:", first)
print("Middle:", middle)
print("Last:", last)
