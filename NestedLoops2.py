
for i in range (3):
    for j in range(5):
        if (i == 0 or i == 2 ):
            print("*",end="")
        elif (j == 0 or j == 4):
            print("*", end="")
        else:
            print(" ",end="")
    print()


#Hollow diamond
print("=====Hollow diamond=====")
print()

num = int(input("Enter a number: "))

for i in range(num):

    # Loop 1: Leading spaces
    for j in range((num-1)-i):
        print(" ", end="")

    # Loop 2: Star positions
    for s in range(2*i+1):
        # Your if/else condition goes here
        if s == 0 or s == 2*i:
            print("*", end="")
        else:
            print(" ", end="")
        

    print()

for i in range(num-2, -1, -1):

    for j in range((num-1)-i):
        print(" ", end="")

    for s in range(2*i+1):
        if s == 0 or s == 2*i:
            print("*", end="")
        else:
            print(" ", end="")

    print()


    
 #Number Hollow diamond
print("=====Number Hollow diamond=====")
print()   
    
numTwo = int(input("Enter a number: "))

for i in range(numTwo):

    # Loop 1: Leading spaces
    for j in range((numTwo-1)-i):
        print(" ", end="")

    # Loop 2: Number positions
    for s in range(2*i+1):
        # Your if/else condition goes here
        if s == 0 or s == 2*i:
            print(i, end="")
        else:
            print(" ", end="")
        

    print()

for i in range(numTwo-2, -1, -1):

    for j in range((numTwo-1)-i):
        print(" ", end="")

    for s in range(2*i+1):
        if s == 0 or s == 2*i:
            print(i, end="")
        else:
            print(" ", end="")

    print()
