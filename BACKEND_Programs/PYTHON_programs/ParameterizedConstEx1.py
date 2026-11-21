#ParameterizedConstEx1.py
class Test:
    def __init__(self,a,b):
        print("I am from Parameterized Constructor")
        self.a=a
        self.b=b
        print("\tVal of a={}".format(self.a))
        print("\tVal of b={}".format(self.b))
        print("--------------------------------")

#Main Program
t1=Test(10,20) # Object Creation--Makes the PVM to Call Parameterized Constructor
t2=Test(100,200) # Object Creation--Makes the PVM to Call Parameterized Constructor
te=Test(1000,2000) # Object Creation--Makes the PVM to Call Parameterized Constructor