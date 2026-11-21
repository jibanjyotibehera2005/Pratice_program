#Program for accepting List of Values from Key Board
#and find their sum by using reduce()
#ReduceFunEx2.py
import functools
print("Enter list of Numerical Values Separated by comma:")
lst=list(map(float,input().split(",")))
print("Given Vals=",lst) # [10,20,30,40,50]
#Code for sum using reduce()
res=functools.reduce(lambda k,v: k+v , lst)
print("Sum=",res)