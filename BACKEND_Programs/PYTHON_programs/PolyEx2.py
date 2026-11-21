#PolyEx2.py
class Circle:
    def draw(self): # Original Method
        print("Circle---Drawing Circle")
class Square(Circle):
    def draw(self):#Overridden Method
        print("Square---Drawing Square")
        super().draw()
class Rect(Square):
    def draw(self):#Overridden Method
        print("Rect---Drawing Rect")
        super().draw()

#Main Program
ro=Rect()
ro.draw()


