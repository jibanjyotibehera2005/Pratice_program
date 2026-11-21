#program for Demonstrating the Functionality of break keyword
#BreakStmtEx1.py
s="PYTHON"
print("By using For Loop")
for ch in s:
    print("\t{}".format(ch))
else:
    print("i am from else part for loop")
print("----------------------------------------------")
#My Req:  I want to display  'PYTH' Only without using Indexing and Slicing
print("By using For Loop")
for ch in s:  # s="PYTHON"
    if(ch=="O"):
        break
    print(ch,end="")
else:
    print("i am from else part for loop")
print() #Empty print() Brings the cursor to the New Line
print("program Execution Completed")

