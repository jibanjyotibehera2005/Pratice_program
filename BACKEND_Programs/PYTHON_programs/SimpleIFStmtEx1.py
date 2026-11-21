#Program for accepting a Value and Decide
#Whether It is Palindrome or Not
#SimpleIFStmtEx1.py
value=input("Enter Any Value:")
if(value==value[::-1]):
    print("\t{} is Palindrome".format(value))
if(value!=value[::-1]):
    print("\t{} is Not Palindrome".format(value))
print("Program Execution Completed")
