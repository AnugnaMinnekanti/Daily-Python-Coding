n=int(input())
arr=[]
for i in range(n):
    a=int(input())
    arr.append(a)
print(arr)
for i in range(len(arr),-1,-1):
    print(arr[i],end=" ")
    