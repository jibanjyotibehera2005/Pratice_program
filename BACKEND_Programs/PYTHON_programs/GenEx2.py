#Program for demonstrating the Functionality of generators
#GenEx2.py
def   kvrrange(Val):
	i=1
	while(i<=Val):
		yield i
		i=i+1


#Main Program
r=kvrrange(5)  # here   r is an object of <class 'generator'>
for val in r:
	print(val)
