#DefaultParameterizedConstEx.py
class Test:
    def __init__(self,a=1,b=2):
        print("I am from Default / Parameterized Constructor")
        self.a=a
        self.b=b
        print("\tVal of a={}".format(self.a))
        print("\tVal of b={}".format(self.b))
        print("--------------------------------")

#Main Program
t1=Test() # Object Creation--Makes the PVM to Call Default Constructor
t2=Test(10,20) # Object Creation--Makes the PVM to Call Parameterized Constructor
t3=Test(1000)
t4=Test(b=1000)
t5=Test(b=400,a=300)