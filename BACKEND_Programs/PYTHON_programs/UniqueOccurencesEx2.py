#program for Getting Unique Occurences from any word /line of Text
#UniqueOccurencesEx2.py
s='MISSISSIPPI'
lst=[] #empty list
for ch in s:
    if ch not in lst:
        lst.append(ch)
else:
    print("".join(lst))
print("-----------------OR------------------------")
s=input("Enter a Word/Line of Text:")
uc=""
for ch in s:
    if ch not in uc:
        uc=uc+ch
else:
    print(uc)
