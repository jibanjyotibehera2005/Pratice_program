#PolyEx1.py
class Circle:
    def draw(self): # Original Method
        print("Circle---Drawing Circle")
class Square(Circle):
    def draw(self):#Overridden Method
        print("Square---Drawing Square")
        super().draw()

#Main Program
so=Square()
so.draw()


