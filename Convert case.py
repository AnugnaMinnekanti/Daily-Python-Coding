# Convert lowercase/uppercase without using fn
s=input()
res=""
for i in s:
    if i>='a' and i<='z':
        res+=chr(ord(i)-32)
    elif i>='A' and i<='Z': 
        res+=chr(ord(i)+32)
    else:
        res+=i
print(res)