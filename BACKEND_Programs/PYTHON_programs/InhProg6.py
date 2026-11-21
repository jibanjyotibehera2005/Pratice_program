#InhProg7.py
class Parent:
    def getParentProperty(self):
        self.pp=float(input("Enter Parent Property:"))
class Child(Parent): # Single Inheritance
    def getChildProperty(self):
        self.cp=float(input("Enter Child Property:"))
    def totalProperty(self ):
        self.getParentProperty()
        self.getChildProperty()
        self.tp=self.pp+self.cp
        print("\tParent Property=",self.pp)
        print("\tChild Property=",self.cp)
        print("\tTotal Property=",self.tp)
#Main Program
co=Child()
co.totalProperty()

