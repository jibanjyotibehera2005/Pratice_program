#Program for Filtering all Even Numbers
#FilterEx3.py
even=lambda val: val%2==0
odd=lambda val: val%2!=0

#Main Program
print("Enter List of Values separated by Comma:")
lst=[float(val) for val in input().split(",")] # List Comprehension
print("List of Given Vals=",lst)
ev=list(filter(even,lst))
od=tuple(filter(odd,lst))
print("List of Even Numbers=",ev)
print("List of Odd Numbers=",od)



