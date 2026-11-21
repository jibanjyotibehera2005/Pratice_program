#Program for Demonstrating the Functionality of Iterators
#ItrObjEx3.py
x={10,"RS",34.56,True,2+3j}  # OR  x=frozenset({10,"RS",34.56,True,2+3j})
print("Content={}   Type={}".format(x,type(x)))
print("------------------------------------------------------------")
#Convert Iterable Object x into Iterator Object by using iter()
itrobj=iter(x)
print("Type={}".format(type(itrobj)))
#To get the value from Iterator Object, we use for loop
for val in itrobj:
	print("\t{}".format(val))
print("------------------------------------------------------------")