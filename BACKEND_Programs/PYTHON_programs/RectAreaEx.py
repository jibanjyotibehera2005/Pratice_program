#Cal Area of Rectangle By using Functions
#RectAreaEx.py
def accepvals():
    print("Enter Length and Breadth")
    L,B=float(input()),float(input())
    return L,B
def calarea():
    L,B=accepvals() # Here One Function Def is Calling another Function Def--Called Function Chanining
    ar=L*B
    dispres(L,B,ar) # Here One Function Def is Calling another Function Def--Called Function Chanining
def dispres(L,B,ar):
    print("-"*50)
    print("\tLength={}".format(L))
    print("\tBreadth={}".format(B))
    print("\tArea={}".format(ar))
    print("-" * 50)
#Main Program
calarea() # Function Call