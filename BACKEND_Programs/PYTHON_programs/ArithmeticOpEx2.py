#Program for Dermonstrating the Functionality of Arithmetic Operators
#ArithmeticOpEx2.py
a,b=float(input("Enter the First Number: ")),float(input("Enter the Second Number: ")) ##Multi Line assignment
ap,sp,mp,dp,fdp,mdp,pop=a+b,a-b,a*b,a/b,a//b,a%b,a**b #Multi Line assignment
print("-"*50)
print("\tResults of Arithmetic Operators")
print("-"*50)
print("\tSum({},{})={}".format(a,b,ap))
print("\tSub({},{})={}".format(a,b,sp))
print("\tMultiply({},{})={}".format(a,b,mp))
print("\tDiv({},{})={}".format(a,b,dp))
print("\tFloor Div({},{})={}".format(a,b,fdp))
print("\tMod Div({},{})={}".format(a,b,mdp))
print("\tPow({},{})={}".format(a,b,pop))
print("-"*50)