# in operator 

numbers = {10, 20, 30, 40, 50}
print(30 in numbers)
print(60 in numbers)

# not in operator 

numbers = {10, 20, 30, 40, 50}

print(60 not in numbers)
print(30 not in numbers)

# Real world Example

registered_students = {'Rahul', 'Amit', 'Keerthi', 'Kiran'}

student = 'Keerthi'
if student in registered_students:
    print("Student is registered.")
else:
    print("Student is not registered.")    
    
 
# Example 
    
registered_students = {"Rahul", "Amit", "Priya", "Kiran"}

student = "Ravi"

if student not in registered_students:
    print("New student. Registration required.")    