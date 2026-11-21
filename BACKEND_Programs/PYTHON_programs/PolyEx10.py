#PolyEx10.py
class Circle:
    def __init__(self): # Original Constructor
        print("__init__()---Circle---Drawing Circle")
class Square:
    def __init__(self): # Overridden Constructor
        print("__init__()---Square---Drawing Square")
        super().__init__()
class Rectangle(Circle,Square):
    def __init__(self):  # Overridden Constructor
        print("__init__()---Rectangle---Drawing Rectangle")
        Square.__init__(self)
        Circle.__init__(self)

#Main Program
ro=Rectangle() # Object Creation
