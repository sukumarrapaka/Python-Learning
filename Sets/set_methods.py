numbers = {10, 20, 30}
print(numbers)

# Adding
numbers.add(40)
print(numbers)
# if the element already exists, Pyhton doesn't add a duplicate
numbers.add(10)
print(numbers)

# update()
numbers = {10, 20, 30}
numbers.update([40, 50, 60])
print(numbers)


# remove()
numbers = {10, 20, 30, 40}
numbers.remove(20) # if element doesn't exist raises a KeyError
print(numbers)

# discard()
numbers = {10, 20, 30, 40}
numbers.discard(20)
numbers.discard(200) # doesn't raise an error when the element is missing
print(numbers)

# pop()
# removes and returns an arbitrary element from the set
numbers = {10, 20, 30, 40}
removed = numbers.pop()
print("Removed:",removed)
print("Remaining:",numbers)


# clear()
# removes all elements from a set
numbers = {10, 20, 30}
numbers.clear()
print(numbers)


# copy()
# create a shallow copy of an existing set

original = {10, 20, 30}
new_set = original.copy()

print("Original:", original)
print("Copied:",new_set)



