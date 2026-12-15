# =====================================
# SET COMPREHENSION IN PYTHON
# =====================================

# 1. Basic Set Comprehension

numbers = [1, 2, 3, 4, 5]

squares = {num ** 2 for num in numbers}

print("Squares:", squares)


# 2. Set Comprehension with Condition

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = {num for num in numbers if num % 2 == 0}

print("Even Numbers:", even_numbers)


# 3. Set Comprehension with Transformation

numbers = [1, 2, 3, 4, 5]

doubled = {num * 2 for num in numbers}

print("Doubled Numbers:", doubled)


# 4. Removing Duplicates

numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = {num for num in numbers}

print("Unique Numbers:", unique_numbers)


# 5. Set Comprehension with Strings

words = ["python", "java", "python", "c", "java"]

unique_words = {word for word in words}

print("Unique Words:", unique_words)