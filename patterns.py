print("half pyramid pattern of stars(*)")
n=int(input("enter the two number of  rows: "))
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print()