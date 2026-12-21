key=int(input())
arr=list(map(int,input().split()))
first=arr[0]
last=len(arr)-1
found=False
while first<=last:
    mid=(first+last)//2
    if arr[mid]==key:
        found=True
        break
    elif(arr[mid]>key):
        last=mid-1
    elif(arr[mid]<key):
        first=mid+1
if(found):
    print("Element found")
else:
    print("Element not found")
        