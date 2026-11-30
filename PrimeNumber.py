n=int(input())
flag= True
for i in range(2,n//2+1):
    if n%i==0:
        flag=False
if (flag):
    print("Prime Number")
else:
    print("Not a prime number")