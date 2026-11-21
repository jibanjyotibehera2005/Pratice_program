#program for Demonstrating continue stmt
#WithoutContinnueStmtEx2.py
s="PYTHON"
print("By using while loop")
i=0
while(i<len(s)):
    print("\t{}".format(s[i]))
    i=i+1
else:
    print("i am from else part of while loop")
print("------------------------------------------")
#My Req:  I want  to disp :  PYHON
i=0
while(i<len(s)): # s="PYTHON"
    if(s[i]=="T"):
        i = i + 1
    else:
        print(s[i],end="")  # PYHON
        i=i+1
else:
    print()
    print("i am from else part of for loop")
print("------------------------------------------")

