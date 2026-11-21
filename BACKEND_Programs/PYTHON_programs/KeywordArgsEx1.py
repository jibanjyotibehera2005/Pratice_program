#program for Showing the Functionality of Keyword Arguments along with Possitional Arguments
#KeywordArgsEx1.py
def  disp(a,b,c,d):
	print("\t{}\t{}\t{}\t{}".format(a,b,c,d))

#Main Program
print("-"*50)
print("\tA\tB\tC\tD")
print("-"*50)
disp(10,20,30,40) # Function Call with Posstional Arguments
disp(c=30,a=10,d=40,b=20) # Function Call with Keyword Arguments
disp(d=40,c=30,b=20,a=10)  # Function Call with Keyword Arguments
disp(10,c=30,d=40,b=20) # Function Call with Posstional and Keyword Arguments
#disp(c=30,d=40,10,20)---SyntaxError: positional argument follows keyword argument
disp(c=30,d=40,a=10,b=20)  # Function Call with Keyword Arguments
disp(10,20,d=40,c=30)  # Function Call with Posstional and Keyword Arguments
print("-"*50)