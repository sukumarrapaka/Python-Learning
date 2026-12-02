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

# Revers a Number

n = int(input("Enter a number: "))
reverse = 0

for i in range(len(str(abs(n)))):
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

print("Reverse:", reverse)

# Prime Number

n = int(input("Enter a number: "))
is_prime = True

if n <= 1:
    is_prime = False
else:
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break

if is_prime:
    print("Prime Number")
else:
    print("Not a Prime Number")
    
# Prime Nubers In Range 

start = int(input("Enter start: "))
end = int(input("Enter end: "))

for n in range(start, end + 1):
    is_prime = True

    if n <= 1:
        is_prime = False
    else:
        for i in range(2, n):
            if n % i == 0:
                is_prime = False
                break

    if is_prime:
        print(n, end=" ")
        
            