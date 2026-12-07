# Changing letter case

text = "hello python"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())
print(text.swapcase())

# Removing Spaces 

text = "  Python   "

print(text.strip())
print(text.lstrip())
print(text.rstrip())

# Searching inside strings

text = "I love Python programming"

print(text.find("Python"))
print(text.index("love"))
print(text.count("o"))

# Replacing characters or words

text = "I love Java"

new_text = text.replace("Java", "Python")

print(new_text)

# checking String contents

text = "Python123"

print(text.isalpha())
print(text.isdigit())
print(text.isalnum())
print(text.islower())
print(text.isupper())

# Spilting And Joining 

text = "Python is easy to learn"

words = text.split()

print(words)

data = "apple,mango,banana"

print(data.split(","))

words = ["Python", "is", "easy"]

result = " ".join(words)

print(result)

# String formating 

name = "Rahul"
age = 20

print("My name is", name, "and my age is", age)

# f- strings

name = "Rahul"
age = 20

print(f"My name is {name} and my age is {age}")

# format() method 

name = "Rahul"
age = 20

print("My name is {} and my age is {}".format(name, age))

# % formatting

name = "Rahul"
age = 20

print("My name is %s and my age is %d" % (name, age))