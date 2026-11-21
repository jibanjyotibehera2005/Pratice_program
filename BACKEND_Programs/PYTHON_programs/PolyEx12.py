#Program for Cal Area of Different Figures
#By using Python with Classes , Objects ,Inheritance and Polymorphism
#PolyEx12.py
class Circle:
    def area(self):  # Original Method
        self.r=float(input("Enter the radius:"))
        self.ac=3.14*self.r**2
        print("\tArea of Circle:{}".format(round(self.ac,2)))
class Square:
    def area(self): # Original Method
        self.s=float(input("Enter the Side:"))
        self.sa=self.s**2
        print("\tArea of Square:{}".format(round(self.sa,2)))
class Rectangle(Square,Circle):
    def area(self):# Overridden Method
        self.L=float(input("Enter Length:"))
        self.B=float(input("Enter Breadth:"))
        self.ar=self.L*self.B
        print("\tArea of Rectangle:{}".format(round(self.ar,2)))
        print("------------------------------------------")
        Square.area(self)
        print("------------------------------------------")
        Circle.area(self)
#Main Program
Rectangle().area() # Calling Instance Method w.r.t Name Lass Object

