#program for accepting a Word OR Line of Text
#and Extract Only Vowels
#ContinnueStmtEx5.py
line=input("Enter a Line of Text/ Word:")
print("Given Line=",line)
vw=[] # Create an empty List
for ch in line:
    if not ch.lower() in list("aeiou"):
        continue
    vw.append(ch)
else:
    print("Vowels List=",vw)
    print("Number Vowels=",len(vw))


