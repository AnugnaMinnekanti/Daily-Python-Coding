# remove vowels from a string
s=input()
v='aeiouAEIOU'
s1=""
for i in s:
    if i not in v:
        s1+=i  
print(s1)