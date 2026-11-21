#program for accepting a Line of Text
#Convert it into Upper Case Completely without using upper()
#ConvertIntoUpperCaseEx.py
line=input("Enter a Line of Text: ") # "pYtHon IS aN OoP LaNG"
uc="" # Empty String
for ch in line:
    if ord(ch) in range(97,123):
        uc=uc+chr(ord(ch)-32)
    else:
        uc=uc+ch
else:
    print("Given Line=",line)
    print("Upper Case=",uc)