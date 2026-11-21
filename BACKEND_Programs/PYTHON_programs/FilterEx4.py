#Program for Filtering all Even Numbers
#FilterEx4.py
print("Enter List of Values separated by Comma:")
lst=[float(val) for val in input().split(",")] # List Comprehension
print("List of Given Vals=",lst)
ev=list(filter(lambda val: val%2==0,lst))
od=tuple(filter(lambda val: val%2!=0,lst))
print("List of Even Numbers=",ev)
print("List of Odd Numbers=",od)



