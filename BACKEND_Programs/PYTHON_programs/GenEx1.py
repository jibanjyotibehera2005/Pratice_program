#Program for demonstrating the Functionality of generators
#GenEx1.py
def   kvrrange(Val):
	i=1
	while(i<=Val):
		yield i
		i=i+1


#Main Program
r=kvrrange(5)  # here   r is an object of <class 'generator'>
#To get the data from generator Object, we next()
print(next(r))
print(next(r))
print(next(r))
print(next(r))
print(next(r))
#print(next(r))--------We get an Error---StopIteration

