#program for Demonstrating the Functionality of break keyword
#BreakStmtEx3.py
s="MISSISSIPPI"
print("By using while Loop")
i=0
while(i<len(s)):
    print("\t{}".format(s[i]))
    i=i+1
else:
    print("i am from else part of while loop")
print("----------------------------------------------")
print("By using while Loop")
#My Req:  I want to display  'MISS' Only without using Indexing and Slicing
i=0
ctr=0 # Counter Variable--Keeps Track of Number of Occurences of 'i'
while(i<len(s)):  #s="MISSISSIPPI"
    if(s[i]=="I"):
        ctr=ctr+1
        if(ctr==2):
            break
    print(s[i],end="")
    i=i+1
else:
    print("i am from else part while loop")
print() #Empty print() Brings the cursor to the New Line
print("program Execution Completed")
