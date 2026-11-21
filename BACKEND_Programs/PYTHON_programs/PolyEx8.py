#PolyEx8.py
class Circle:
    def draw(self): # Original Method
        print("Circle---Drawing Circle")
class Square:
    def draw(self):#Overridden Method
        print("Square---Drawing Square")
class Rect(Square,Circle):
    def draw(self):#Overridden Method
        print("Rect---Drawing Rect")
        Square.draw(self)
        Circle.draw(self)

#Main Program
ro=Rect()
ro.draw()


