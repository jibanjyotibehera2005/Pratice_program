#program for Demonstrating without using continue stmt
#WithoutContinnueStmtEx1.py
s="PYTHON"
print("By using for loop")
for ch in s:
    print("\t{}".format(ch))
else:
    print("i am from else part of for loop")
print("------------------------------------------")
#My Req:  I want  to disp :  PYHON
for ch in s: # s="PYTHON"
    if(ch=="T"):pass
    else:
        print(ch,end="")  # PYHON
else:
    print()
    print("i am from else part of for loop")
print("------------------------------------------")

