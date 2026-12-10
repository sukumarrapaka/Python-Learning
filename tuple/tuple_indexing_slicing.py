numbers = (10, 20, 30, 40, 50)

# positive Indexing

print(numbers[0])
print(numbers[2])
print(numbers[4])

# Negative Indexing

print(numbers[-1])
print(numbers[-2])
print(numbers[-3])

# Slicing 

numbers = (10, 20, 30, 40, 50)

print(numbers[1:4])   # (20, 30, 40)
print(numbers[:3])    # (10, 20, 30)
print(numbers[2:])    # (30, 40, 50)
print(numbers[::2])   # (10, 30, 50)
print(numbers[::-1])  # (50, 40, 30, 20, 10)