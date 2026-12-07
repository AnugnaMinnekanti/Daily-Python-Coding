'''
1
1 2
1 2 3
'''
n=int(input())
for i in range(n+1):
    for j in range(i):
        print(j+1,end=" ")
    print()