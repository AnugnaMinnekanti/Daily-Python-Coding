key=int(input())
arr=list(map(int,input().split()))
found= False
for i in range(len(arr)):
    if(arr[i]==key):
        found=True
        break
if(found):
    print("Elment found")
else:
    print("Element not found")