#Program for accepting any Value and Decide whether It is Palindrome or not
#AnonymousFunEx2.py
palindrome=lambda val:"Palindrome" if val==val[::-1] else "Not Palindrome"

#Main Program
value=input("Enter Any Value:")
res=palindrome(value)
print("{} is {}".format(value,res))
