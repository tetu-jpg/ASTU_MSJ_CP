t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    count=0
    move=0
    for i in  range(n):
        if s[i]=="(":
            count+=1
        elif count >0:
            count-=1
        else:
            move+=1
    print(move)
