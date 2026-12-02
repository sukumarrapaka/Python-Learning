# Print Numbers
for i in range(1, 101):
    print(i)
    
# Even Numbers

for i in range(2, 51, 2):
    print(i)
    
# Sum of Natural Numbers 

n = int(input("Enter n: "))
total = 0

for i in range(1, n + 1):
    total += i

print(total)

# Multiplication Table 

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)
    
    
# Factorial 

n = int(input("Enter a number: "))
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)            

# Sum of Digits

n = int(input("Enter a number: "))
total = 0

for i in range(len(str(abs(n)))):
    digit = n % 10
    total += digit
    n //= 10

print("Sum:", total)

