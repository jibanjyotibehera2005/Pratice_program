#Program for Cal Area of Different Figures
#By using Python with Classes , Objects ,Inheritance and Polymorphism
#PolyEx13.py
class Circle:
    def area(self,r):  # Original Method
        self.ac=3.14*r**2
        print("\tArea of Circle:{}".format(round(self.ac,2)))
class Square:
    def area(self,s): # Original Method
        self.sa=s*s
        print("\tArea of Square:{}".format(round(self.sa,2)))
class Rectangle(Square,Circle):
    def area(self,L,B):# Overridden Method
        self.ar=L*B
        print("\tArea of Rectangle:{}".format(round(self.ar,2)))
        print("------------------------------------------")
        super().area(float(input("Enter Side Value:")))
        print("------------------------------------------")
        Circle.area(self,float(input("Enter the Radius:")))
        print("------------------------------------------")

#Main Program
L=float(input("Enter Length:"))
B=float(input("Enter Breadth:"))
Rectangle().area(L,B) # Calling Instance Method w.r.t Name Lass Object

