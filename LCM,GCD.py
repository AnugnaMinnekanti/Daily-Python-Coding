# LCM
a=int(input())
b=int(input())
i=max(a,b)
while True:
    if a%i==0 and b%i==0:
        lcm=i
        print("lcm:",lcm)
        break 
    i+=1
    
#gcd
gcd=(a*b)//i
print("gcd:",gcd)