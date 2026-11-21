#
#NotTupleCompEx.py
lst=[10,20,21,34,33,36,37,17,18]
print("List of Vals=",lst)
x=(val  for val in lst if val%2==0)
print(x,type(x))   # <class, generator>
#Convert Generator Object into tuple/list/set type
y=set(x)
print(y,type(y))