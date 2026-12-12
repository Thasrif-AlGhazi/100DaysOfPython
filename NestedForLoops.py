a=int(input("Enter the Bigging range: "))
b=int(input("Enter the End range: "))

for i in range(a,b+1):
    print(f"=====Table {i}=====")
    for j in range(1,11):
        result = i * j
        print(f"{i} x {j} = {result}")
    print()



#Diamond Design
print("=====Diamond Design=====")
print()
for i in range(5):
    for j in range(4-i):
        print(" ",end="")
    for s in range(2 * i + 1):
        print("*",end="")
    print()
for i in range(3,-1,-1):
    for j in range(4-i):
        print(" ",end="")
    for s in range(2 * i + 1):
        print("*",end="")
    print()



    

