#Program for Cal Area of Different Figures
#By using Python with Classes , Objects ,Inheritance and Polymorphism
#PolyEx13.py
class Circle:
    def __init__(self,r):  # Original Constructor
        self.ac=3.14*r**2
        print("\tArea of Circle:{}".format(round(self.ac,2)))
class Square:
    def __init__(self,s): # Original Constructor
        self.sa=s*s
        print("\tArea of Square:{}".format(round(self.sa,2)))
class Rectangle(Square,Circle):
    def __init__(self,L,B):# Overridden Constructor
        self.ar=L*B
        print("\tArea of Rectangle:{}".format(round(self.ar,2)))
        print("------------------------------------------")
        super().__init__(float(input("Enter Side Value:")))
        print("------------------------------------------")
        Circle.__init__(self,float(input("Enter the Radius:")))
        print("------------------------------------------")

#Main Program
L=float(input("Enter Length:"))
B=float(input("Enter Breadth:"))
Rectangle(L,B) # Name_less Object Creation--Calling Parameterized Constructor

