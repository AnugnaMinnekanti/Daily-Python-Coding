n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
maxi=arr[0]
sec=arr[0]
for i in range(1,len(arr)):
    if arr[i]>maxi:
        sec=maxi
        maxi=arr[i]
    elif arr[i]>sec and arr[i]!=maxi:
        sec=arr[i]
print("second largest:",sec)