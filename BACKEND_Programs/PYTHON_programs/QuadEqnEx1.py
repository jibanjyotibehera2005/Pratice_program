#Program for Finding Roots of Quadratic Equation
#QuadEqnEx1.py
def acceptvals():
    print("Enter Three Value for a,b,c")
    a,b,c=float(input()),float(input()),float(input())
    return a,b,c
def calroots():
    a,b,c=acceptvals() # Function Call
    D=(b**2-4*a*c)**0.5
    if(type(D)==float):
        if(D>0):
            print("Roots are Real and Distinct")
            r1=(-b+D)/(2*a)
            r2=(-b-D)/(2*a)
            print("\tRoot1={}".format(r1))
            print("\tRoot2={}".format(r2))
        elif(D==0):
            print("Roots are Real and Equal")
            r1=-b/(2*a)
            r2=-b/(2*a)
            print("\tRoot1={}".format(r1))
            print("\tRoot2={}".format(r2))
    else:
        print("Roots are Imaginary ")
        r1 = (-b + D) / (2 * a)
        r2 = (-b - D) / (2 * a)
        print("\tRoot1={}".format(r1))
        print("\tRoot2={}".format(r2))

#Main Program
calroots()

