
# ==========================================
# 1. EVEN OR ODD
# ==========================================

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# ==========================================
# 2. POSITIVE, NEGATIVE OR ZERO
# ==========================================

num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


# ==========================================
# 3. LARGEST OF TWO NUMBERS
# ==========================================

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is the largest")
elif b > a:
    print(b, "is the largest")
else:
    print("Both numbers are equal")


# ==========================================
# 4. VOTING ELIGIBILITY
# ==========================================

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")


# ==========================================
# 5. LEAP YEAR
# ==========================================

year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")


# ==========================================
# 6. PASS OR FAIL
# ==========================================

marks = int(input("Enter your marks: "))

if marks >= 35:
    print("Pass")
else:
    print("Fail")
