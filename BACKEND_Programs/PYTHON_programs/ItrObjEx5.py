#Program for Demonstrating the Functionality of Iterators
#ItrObjEx5.py
x="PYTHON"
print("Content={}   Type={}".format(x,type(x)))
print("------------------------------------------------------------")
#Convert Iterable Object x into Iterator Object by using iter()
itrobj=iter(x)
print("Type={}".format(type(itrobj)))   
#To get the value from Iterator Object, we use for loop
for k in itrobj:
	print("{}".format(k))
print("------------------------------------------------------------")