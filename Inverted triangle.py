n=int(input("enter a number"))
for i in range(n+1):
    for j in range(i,n):
        print("*",end=' ')
    print()