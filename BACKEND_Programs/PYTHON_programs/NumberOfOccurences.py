#program for Finding Number of occurences of Every Char/Value in word /line of Text
#NumberOfOccurences.py
line=input("Enter a Line of Text/Word:")
noc={}  #Empty Dict
for ch in line:
    if ch not in noc and (not ch.isspace()):
        noc[ch]=1
    elif ch in noc and (not ch.isspace()):
        noc[ch]=noc[ch]+1
else:
    print(noc)