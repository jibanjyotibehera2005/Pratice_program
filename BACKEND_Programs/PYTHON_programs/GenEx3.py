#Program for demonstrating the Functionality of generators
#GenEx3.py
def   kvrrange(Start,Stop):
	while(Start<=Stop):
		yield Start
		Start=Start+1

#Main Program
r=kvrrange(10,15)  # here   r is an object of <class 'generator'>
for val in r:
	print(val)
