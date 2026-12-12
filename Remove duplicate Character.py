s=input()
str=""
for i in s:
    if i not in str:
        str+=i 
    else:
        continue
print(str)