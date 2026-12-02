n=int(input())
temp=n
sum=0
while(n!=0):
    n1=n%10
    sum=sum*10+n1
    n//=10
if(temp==sum):
    print("Palindrome")
else:
    print("Not a Palindrome")