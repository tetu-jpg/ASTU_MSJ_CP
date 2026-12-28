
t=int(input())
team1=[]
team2=[]
for _ in range(t):
    strs=input()
    s=strs.upper()

    if len(team1)==0 and len(team2)==0:
        team1.append(s)
    else:
        if s in team1:
            team1.append(s)
        else:
            team2.append(s)
if len(team1)>len(team2):
    print(team1[0])
else:
    print(team2[0])
