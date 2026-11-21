#DefaultConstEx1.py
class Test:
    def __init__(self):
        print("I am from Default Constructor")
        self.a=1
        self.b=2
        print("\tVal of a={}".format(self.a))
        print("\tVal of b={}".format(self.b))
        print("--------------------------------")

#Main Program
t1=Test() # Object Creation--Makes the PVM to Call Default Constructor
t2=Test() # Object Creation--Makes the PVM to Call Default Constructor
te=Test() # Object Creation--Makes the PVM to Call Default Constructor