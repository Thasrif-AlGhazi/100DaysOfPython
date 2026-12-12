numbers = [14, 28, 35, 42, 56, 63, 70]

num = int(input("Enter a number: "))
found = False

for i in numbers:
    if i == num:
        found = True
        break
    

if found:
    print("Number found!")
else:
    print("Number not found!")
    

