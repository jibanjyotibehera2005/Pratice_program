#program for Accepting any Value and
# Decide whether It is Palindrome or not
#TernaryOpEx1.py
value=input("Enter Any Value:")
res="Palindrome" if value==value[::-1]	else "Not Palindrome"
print("{} is {}".format(value,res))