
# 1. Stop at 7

i = 1

while i <= 10:
    if i == 7:
        break

    print(i)
    i += 1


# ==================================
# 2. Skip Multiples of 3
# ==================================

i = 1

while i <= 20:
    if i % 3 == 0:
        i += 1
        continue

    print(i)
    i += 1


# ==================================
# 3. Stop at Zero
# ==================================

while True:
    num = int(input("Enter a number: "))

    if num == 0:
        break

    print(num)


# ==================================
# 4. Skip Negative Numbers
# ==================================

i = -5

while i <= 10:
    if i < 0:
        i += 1
        continue

    print(i)
    i += 1


# ==================================
# 5. First Divisible Number
# ==================================

i = 1

while i <= 100:
    if i % 7 == 0 and i % 11 == 0:
        print(i)
        break

    i += 1


# ==================================
# 6. Password Attempts
# ==================================

password = "python123"
attempts = 0

while attempts < 3:
    user_input = input("Enter password: ")
    attempts += 1

    if user_input == password:
        print("Login Successful!")
        break

    print("Incorrect Password!")

else:
    print("Maximum attempts reached!")


# ==================================
# 7. Sum Until Negative
# ==================================

total = 0

while True:
    num = int(input("Enter a number: "))

    if num < 0:
        break

    total += num

print("Sum =", total)


# ==================================
# 8. First Prime Number
# ==================================

num = 2

while num <= 100:
    i = 2
    is_prime = True

    while i <= num // 2:
        if num % i == 0:
            is_prime = False
            break

        i += 1

    if is_prime:
        print("First prime number:", num)
        break

    num += 1


# ==================================
# 9. Skip Vowels
# ==================================

ch = 'a'

while ch <= 'z':
    if ch in "aeiou":
        ch = chr(ord(ch) + 1)
        continue

    print(ch)
    ch = chr(ord(ch) + 1)


# ==================================
# 10. ATM Menu
# ==================================

balance = 5000

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("Balance:", balance)

    elif choice == 2:
        amount = int(input("Enter deposit amount: "))

        if amount > 0:
            balance += amount
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    elif choice == 3:
        amount = int(input("Enter withdrawal amount: "))

        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal successful!")
        else:
            print("Invalid amount or insufficient balance!")

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")


# ==================================
# 11. Prime Numbers 1-100
# ==================================

num = 2

while num <= 100:
    i = 2
    is_prime = True

    while i <= num // 2:
        if num % i == 0:
            is_prime = False
            break

        i += 1

    if is_prime:
        print(num)

    num += 1


# ==================================
# 12. Number Search
# ==================================

arr = [10, 20, 30, 40, 50]
target = 30

i = 0
found = False

while i < len(arr):
    if arr[i] == target:
        found = True
        break

    i += 1

if found:
    print("Number found!")
else:
    print("Number not found!")
