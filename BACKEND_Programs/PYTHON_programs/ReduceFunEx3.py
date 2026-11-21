#Program for accepting List of Values and Find Biggest among them
#By using reduce()
import functools
print("Enter List of Values Separated By comma:")
vals=tuple(map(float,input().split(","))) # vals=[10,2,13,4,14,5]
bv=functools.reduce(lambda k,v: k if k>v else v , vals)
print("Max({})={}".format(vals,bv))
