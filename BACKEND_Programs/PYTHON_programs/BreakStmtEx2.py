#program for Demonstrating the Functionality of break keyword
#BreakStmtEx2.py
s="PYTHON"
print("By using while Loop")
i=0
while(i<len(s)):
    print("\t{}".format(s[i]))
    i=i+1
else:
    print("i am from else part of while loop")
print("----------------------------------------------")
#My Req:  I want to display  'PYTH' Only without using Indexing and Slicing
print("By using while  Loop")
i=0
while(i<len(s)):  # s="PYTHON"
    if(s[i]=="O"):
        break
    print(s[i],end="")
    i=i+1
else:
    print("i am from else part while loop")
print() #Empty print() Brings the cursor to the New Line
print("program Execution Completed")

