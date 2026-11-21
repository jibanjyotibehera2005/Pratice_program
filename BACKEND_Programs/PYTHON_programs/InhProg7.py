class GrandParent:
    def getGrandParentProperty(self):
        self.gpp=float(input("Enter Grand Parent Property:"))
class Parent(GrandParent):
    def getParentProperty(self):
        self.pp=float(input("Enter Parent Property:"))
class Child(Parent): # Multi Level Inheritance
    def getChildProperty(self):
        self.cp=float(input("Enter Child Property:"))
    def totalProperty(self ):
        self.getGrandParentProperty()
        self.getParentProperty()
        self.getChildProperty()
        self.tp=self.gpp+self.pp+self.cp
        print("\tGrand Parent Property=", self.gpp)
        print("\tParent Property=",self.pp)
        print("\tChild Property=",self.cp)
        print("\tTotal Property=",self.tp)
#Main Program
co=Child()
co.totalProperty()

