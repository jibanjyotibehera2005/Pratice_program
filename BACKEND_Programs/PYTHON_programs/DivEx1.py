#Program for Cal Div of Two Numbers
#DivEx1.py
print("Program Execution Started")
a=input("\tEnter First Value:")
b=input("\tEnter Second Value:")
#Convert str values into int/float
x=float(a)  #  exception generated stmt----ValueError
y=float(b)#  exception generated stmt----ValueError
print("\tFirst Value=",x)
print("\tSecond Value=",y)
z=x/y   #  exception generated stmt----ZeroDivisionError
print("\tDiv=",z)
print("Program Execution ended")