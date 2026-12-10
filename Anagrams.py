'''
s1= input()
s2=input()
if(sorted(s1)==sorted(s2)):
    print("Anagrams")
else:
    print("Not Anagrams")
'''
s1=input()
s2=input()

if(len(s1)==len(s2)):
    flag= True
    for i in s1:
        if(s1.count(i)!=s2.count(i)):
            flag=False
            break
    if(flag):
        print("Anagrams")
    else:
        print("Not Anagrams")
else:
    print("Not Anagrams")