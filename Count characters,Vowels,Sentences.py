# Count words,characters,senetences
s=input()
ccount=0
wcount=1
scount=0
for i in s:
    if i==' ':
        wcount+=1
for i in s:
    ccount+=1
for i in s:
    if i=='.' or i=='?' or i=='!':
        scount+=1
print("Words:",wcount)
print("Characters:",ccount)
print("Sentences:",scount)