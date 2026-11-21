#Program for accepting a Value and Decide
#Whether It is Palindrome or Not
#IfElseStmtEx1.py
value=input("Enter Any Value:")
if(value==value[::-1]):
    print("\t{} is Palindrome".format(value))
else:
    print("\t{} is Not Palindrome".format(value))
print("Program Execution Completed")