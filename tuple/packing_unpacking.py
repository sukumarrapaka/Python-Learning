# Packing

student = "Rahul", 20, "CSE"

# Unpacking 

student = ("Rahul", 20, "CSE")

name, age, department = student

print(name)
print(age)
print(department)

# Extened Unpacking

numbers = (10, 20, 30, 40, 50)

a, *b, c = numbers

print(a)  
print(b)  
print(c)  

# Variable swapping

a = 10
b = 20 

a, b = b, a

print(a, b)

# Nested tuples 

students = (
    ("Rahul", 20),
    ("Amit", 21),
    ("Priya", 19)
)

print(students[0])
# ('Rahul', 20)

print(students[0][0])
# Rahul

print(students[1][1])
# 21