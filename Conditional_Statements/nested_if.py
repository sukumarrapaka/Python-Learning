

# Positive number and even or odd

n = int(input("Enter the number: "))

if n > 0 :
    if n % 2 == 0:
        print("The Number is Positive Even Number")
    else:
        print("The Number is Positive odd Number")
else:
    if n % 2 == 0:
       print("The Number is Negative Even Number")
    else:
        print("The Number is Positive odd Number")
        
        
# Student Admission System 

marks = int(input("Enter the marks: "))
attendance = int(input("Enter the Attendance: "))

if marks >= 60 :
    if attendance >= 75:
        print("Admission Approved")
    else: 
        print("Due to less Attendance Admission not Approved")           
else:
    print("Due to less marks Admission not Approved")    
    
    
# Bank Loan Eligibility

age = int(input("Enter your Age: "))
monthly_salary = int(input("Enter your salary : "))
credit_score = int(input("Enter your creidt score: "))

if age > 21 and age < 60:
    if monthly_salary >= 25000:
        if credit_score >= 700:
            print("Loan is Approved")                
        else:
            print("Due to less Credit Score Loan is not Approved")   
    else:
        print("Due to less Monthly Salary Loan is not Approved")    
else:
    print("Due to less Age Loan is not Approved")     
    
    
    
# Online Shopping Discount

purchase_amount = float(input("Enter total purchase amount: ₹"))
membership = input("Enter membership (Premium/Regular): ")
coupon = input("Is coupon available? (Yes/No): ")

if purchase_amount >= 5000:

    if membership == "Premium":
        discount = 20

    else:
        discount = 10

else:

    if coupon == "Yes":
        discount = 5

    else:
        discount = 0

discount_amount = purchase_amount * discount / 100
final_amount = purchase_amount - discount_amount

print("Discount:", discount, "%")
print("Discount Amount: ₹", discount_amount)
print("Final Amount: ₹", final_amount)