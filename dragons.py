s,n=map(int,input().split())
lists=[]
listsy=[]
for _ in range(n):
    x,y=map(int,input().split())
    lists.append(x)
    listsy.append(y)

for i in range(n):
    for j in range(n-1):
        if lists[j]>lists[j+1]:
            lists[j],lists[j+1]=lists[j+1],lists[j]
            listsy[j],listsy[j+1]=listsy[j+1],listsy[j]
for i in range(n):
    if s  <= lists[i]:
        flag=True
        print("NO")
        exit()
    s+=listsy[i]
print("YES")
