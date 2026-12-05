# Square pattern 

for i in range(1,6):
    for j in range(1,6):
        print("*",end=" ")
    print()    
    
    
# Right Angled Triangle

for i in range(6):
    for j in range(i):
        print("*",end=" ")
    print()
            
            
# Inverted Triangle

for i in range(5):
    for j in range(5 - i):
        print("*", end=" ")
    print()
    
    
# Repeated Number Triangle

for i in range(6):
    for j in range(i):
        print(i , end=" ")
        
    print()
    
# Number Triangle

for i in range(1,6):
    for j in range(1,i+1):
        print(j, end=" ")
        
    print()    
    
    
# Inverted Number Triangle

for i in range(1,6):
    for j in range(1,7 - i):
        print(j, end=" ")
        
    print()
    
# Right-Aligned Triangle

for i in range(1,6):

    for j in range(5 - i):
        print(" ", end=" ")

    for j in range(i):
        print("*", end=" ")

    print()
    
# Pyramid Pattern

for i in range(1,6):

    for j in range(5 - i):
        print(" ", end="")

    for j in range(i):
        print("*", end="")
        
    for j in range(i-1):
        print("*",end="")    

    print()
    
# Inverted Pyramid

for i in range(1,6):
    for j in range(i-1):
        print(" ",end="")
        
    for j in range(6-i):
        print("*",end="")
        
    for j in range(1,6-i):
        print("*",end="")
        
    print()
    
