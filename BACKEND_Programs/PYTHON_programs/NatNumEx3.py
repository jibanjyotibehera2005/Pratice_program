#program for Finding Sum of Squares of N Natual Numbers
#NatNumEx3.py
n=int(input("Enter How Many Natual Numbers Sum u want:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    s,ss,cs=0,0,0  # Multi Line assignment stmt
    print("---------------------------------------------")
    print("Natual Nums\t\tSquares\t\tCubes")
    print("---------------------------------------------")
    i=1
    while(i<=n):
        print("\t{}\t\t\t{}\t\t\t{}".format(i,i**2,i**3))
        s=s+i  # Nat Nums Sum
        ss=ss+i**2 # Nat Nums Squares Sum
        cs=cs+i**3 # Nat Nums Cubes Sum
        i=i+1
    else:
        print("---------------------------------------------")
        print("\t{}\t\t\t{}\t\t\t{}".format(s,ss,cs))
        print("---------------------------------------------")