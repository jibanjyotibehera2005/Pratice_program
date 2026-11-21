#PolyEx6.py
class Circle:
    def __init__(self): # Original Constructor
        print("__init__()---Circle---Drawing Circle")
class Square(Circle):
    def __init__(self): # Overridden Constructor
        print("__init__()---Square---Drawing Square")
class Rectangle(Square):
    def __init__(self):# Overridden Constructor
        print("__init__()---Rectangle---Drawing Rectangle")
        Circle.__init__(self)  # Class Name Approach
        Square.__init__(self)  # Class Name Approach

#Main Program
ro=Rectangle() # Object Creation



