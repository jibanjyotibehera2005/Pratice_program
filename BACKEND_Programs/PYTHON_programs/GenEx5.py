#Program for Generating the functionality of generators
#GenEx5.py
def   getcourses():
	yield "PYTHON"
	yield "HTML"
	yield "DSA"
	yield "Django"

#Main Program
crs=getcourses() # here crs is Called  Object of <class,generator>
print(next(crs))
print(next(crs))
for x in crs:
	print("\t{}".format(x))
