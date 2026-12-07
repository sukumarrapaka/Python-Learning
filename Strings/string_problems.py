# Reverse a string

text = input("Enter a string: ")
reverse = text[::-1]
print("Reverse:",reverse)

# Check palindrome

text = input("Enter a String: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
    
# Count vowels

text = input("Enter a string: ")

count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Vowels:", count)  


# Count words in a sentence

text = input("Enter a sentence: ")

words = text.split()

print("Total words:", len(words))

# Count frequency of a character 

text = input("Enter a string: ")
ch = input("Enter character: ")

count = text.count(ch)

print("Frequency:", count)

# Remove spaces from a string

text = input("Enter a string: ")

result = text.replace(" ", "")

print(result)

# Find duplicates characters 
text = input("Enter a string: ")

for ch in set(text):
    if text.count(ch) > 1:
        print(ch, ":", text.count(ch))
        
#  Check whether two strings are anagrams

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

if sorted(str1) == sorted(str2):
    print("Anagrams")
else:
    print("Not Anagrams")