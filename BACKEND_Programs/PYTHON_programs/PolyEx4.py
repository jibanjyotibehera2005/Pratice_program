#PolyEx4.py
class Circle:
    def __init__(self): # Original Constructor
        print("__init__()---Circle---Drawing Circle")
class Square(Circle):
    def __init__(self): # Overridden Constructor
        print("__init__()---Square---Drawing Square")
        super().__init__()

#Main Program
so=Square() # Object Creation



