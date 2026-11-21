#Program for accepting List of Values (Nums,strs and special symbols)
#Filter Only Str Data Only
#FilterEx4.py
print("Enter List of Values separated by Comma:")
values=[val for val in input().split(",")]
print("List of Values:",values ) #
strdata=list(filter(lambda val:val.isalpha(),values))
print("Lits of Str Values=",strdata)