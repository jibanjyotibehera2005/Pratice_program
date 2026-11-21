#Program for demonstrating the Functionality of generators
#GenEx4.py
def   kvrrange(Start,Stop,Step):
	while(Start<=Stop):
		yield Start
		Start=Start+Step

#Main Program
r=kvrrange(10,21,2)  # here   r is an object of <class 'generator'>
for val in r:
	print(val)
print("-----------------------------------------")
r1=kvrrange(100,161,10)
for val in r1:
	print(val)
