s=input()
if s==s.upper():
    low=s.lower()
    print(low)
elif s[1:]==s[1:].upper():
    low=s.lower()
    sting=low.capitalize()
    print(sting)
else:
    print(s)



