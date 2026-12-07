'''
1
2 3
4 5 6
7 8 9 10
'''
n=int(input())
val=1
for i in range(n+1):
    for j in range(i):
        print(val,end=" ")
        val=val+1
    print()