
# ==========================================
# 1. PRINT NUMBERS FROM 1 TO 100
# ==========================================

i = 1

while i <= 100:
    print(i)
    i += 1


# ==========================================
# 2. PRINT EVEN NUMBERS FROM 1 TO 50
# ==========================================

i = 1

while i <= 50:
    if i % 2 == 0:
        print(i)
    i += 1


# ==========================================
# 3. SUM OF NATURAL NUMBERS
# ==========================================

n = int(input("Enter n: "))

i = 1
total = 0

while i <= n:
    total += i
    i += 1

print("Sum:", total)


# ==========================================
# 4. MULTIPLICATION TABLE
# ==========================================

n = int(input("Enter a number: "))

i = 1

while i <= 10:
    print(n, "x", i, "=", n * i)
    i += 1


# ==========================================
# 5. COUNT DIGITS
# ==========================================

n = int(input("Enter a number: "))

n = abs(n)
count = 0

if n == 0:
    count = 1

while n > 0:
    count += 1
    n //= 10

print("Number of digits:", count)


# ==========================================
# 6. SUM OF DIGITS
# ==========================================

n = int(input("Enter a number: "))

n = abs(n)
total = 0

while n > 0:
    digit = n % 10
    total += digit
    n //= 10

print("Sum of digits:", total)


# ==========================================
# 7. REVERSE A NUMBER
# ==========================================

n = int(input("Enter a number: "))

reverse = 0
sign = -1 if n < 0 else 1
n = abs(n)

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

print("Reverse:", sign * reverse)


# ==========================================
# 8. PALINDROME NUMBER
# ==========================================

n = int(input("Enter a number: "))

original = n
temp = abs(n)
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

if original >= 0 and original == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")


# ==========================================
# 9. FACTORIAL
# ==========================================

n = int(input("Enter a number: "))

fact = 1
i = 1

while i <= n:
    fact *= i
    i += 1

print("Factorial:", fact)


# ==========================================
# 10. PRIME NUMBER
# ==========================================

n = int(input("Enter a number: "))

i = 2
is_prime = n > 1

while i <= n // i and is_prime:
    if n % i == 0:
        is_prime = False
    i += 1

if is_prime:
    print("Prime Number")
else:
    print("Not a Prime Number")


# ==========================================
# 11. FIBONACCI SERIES
# ==========================================

n = int(input("Enter number of terms: "))

a = 0
b = 1
i = 1

while i <= n:
    print(a, end=" ")
    a, b = b, a + b
    i += 1

print()


# ==========================================
# 12. ARMSTRONG NUMBER
# ==========================================

n = int(input("Enter a number: "))

original = n
temp = abs(n)

count = len(str(temp))
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** count
    temp //= 10

if original >= 0 and total == original:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")


# ==========================================
# 13. GCD OF TWO NUMBERS
# ==========================================

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = abs(a)
b = abs(b)

while b != 0:
    temp = b
    b = a % b
    a = temp

print("GCD:", a)


# ==========================================
# 14. NUMBER GUESSING GAME
# ==========================================

secret = 25
guess = 0

while guess != secret:
    guess = int(input("Guess the number: "))

    if guess > secret:
        print("Too High")

    elif guess < secret:
        print("Too Low")

    else:
        print("Correct Guess!")


# ==========================================
# 15. STRONG NUMBER
# ==========================================

n = int(input("Enter a number: "))

original = n
temp = abs(n)
total = 0

while temp > 0:
    digit = temp % 10

    fact = 1
    i = 1

    while i <= digit:
        fact *= i
        i += 1

    total += fact
    temp //= 10

if original >= 0 and total == original:
    print("Strong Number")
else:
    print("Not a Strong Number")
