#program for Demonstrating continue stmt
#ContinnueStmtEx2.py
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
        continue
    print(s[i],end="")  # PYHON
    i=i+1
else:
    print()
    print("i am from else part of for loop")
print("------------------------------------------")

