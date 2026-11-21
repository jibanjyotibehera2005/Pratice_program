#PolyEx2.py
class Circle:
    def draw(self): # Original Method
        print("Circle---Drawing Circle")
class Square(Circle):
    def draw(self):#Overridden Method
        print("Square---Drawing Square")

class Rect(Square):
    def draw(self):#Overridden Method
        print("Rect---Drawing Rect")
        Circle.draw(self) # Class Name approach
        Square.draw(self) # Class Name approach

#Main Program
ro=Rect()
ro.draw()


