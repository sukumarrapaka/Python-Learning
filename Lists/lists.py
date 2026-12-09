# Creating a list

# Empty list
numbers = []

# List of integers
numbers = [10, 20, 30, 40]

# List of strings
names = ["Rahul", "Aman", "Priya"]

# Mixed data types
data = [10, "Python", 3.14, True]

# Accessing elements
fruits = ["Apple", "Banana", "Mango"]

print(fruits[0])  
print(fruits[1])  
print(fruits[2])  

# Modifying elements

fruits = ["Apple", "Banana", "Mango"]

fruits[1] = "Orange"

print(fruits)

# Finding the length

numbers = [10, 20, 30, 40, 50]

print(len(numbers))



# Python List Indexing and Slicing

numbers = [10, 20, 30, 40, 50, 60]

# 1. Positive Indexing
print(numbers[0])
print(numbers[2])

# 2. Negative Indexing
print(numbers[-1])
print(numbers[-2])

# 3. Basic Slicing
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[:])

# 4. Slicing with Step
print(numbers[::2])
print(numbers[::3])
print(numbers[1::2])

# 5. Reverse using Slicing
print(numbers[::-1])
print(numbers[4:1:-1])


