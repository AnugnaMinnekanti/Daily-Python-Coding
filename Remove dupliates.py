arr=list(map(int,input().split()))
seen=[]
for i in range(len(arr)):
    if arr[i] not in seen:
        seen.append(arr[i])
    else:
        continue
print(seen)