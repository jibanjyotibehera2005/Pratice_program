#Program for Demonstrating the Functionality of Iterators
#ItrObjEx4.py
x={1:"PYTHON",2:"C",3:"C++",4:"Java"}
print("Content={}   Type={}".format(x,type(x)))
print("------------------------------------------------------------")
#Convert Iterable Object x into Iterator Object by using iter()
itrobj=iter(x)
print("Type={}".format(type(itrobj)))   
#To get the value from Iterator Object, we use for loop
for k in itrobj:
	print("\t{}--->{}".format(k,x.get(k)))  # OR print("\t{}--->{}".format(k,x[k]))
print("------------------------------------------------------------")