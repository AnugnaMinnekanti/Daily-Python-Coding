s1=input()
dict={}
for i in s1:
    if i in dict:
        dict[i]=dict[i]+1
    else:
        dict[i]=1
print(dict)