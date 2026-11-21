#program for Demonstrating the Functionality of break keyword
#BreakStmtEx4.py
s="MISSISSIPPI"
print("By using For Loop")
for ch in s:
    print("\t{}".format(ch))
else:
    print("i am from else part for loop")
print("----------------------------------------------")
#My Req:  I want to display  'MISS' Only without using Indexing and Slicing
print("By using For Loop")
ctr=0
for ch in s:  # s="MISSISSIPPI"
    if(ch=="I"):
        ctr=ctr+1
        if(ctr==2):
            break
    print(ch,end="")
else:
    print("i am from else part for loop")
print() #Empty print() Brings the cursor to the New Line
print("program Execution Completed")

