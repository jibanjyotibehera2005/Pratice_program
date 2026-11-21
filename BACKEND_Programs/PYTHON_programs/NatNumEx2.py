#program for Finding Sum of Squares of N Natual Numbers
#NatNumEx2.py
n=int(input("Enter How Many Natual Numbers Sum u want:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    s=0
    ss=0
    print("---------------------------------------------")
    print("Natual Nums\t\tSquares")
    print("---------------------------------------------")
    for i in range(1,n+1):
        print("\t{}\t\t\t{}".format(i,i**2))
        s=s+i  # Nat Nums Sum
        ss=ss+i**2 # Nat Nums Squares Sum
    else:
        print("---------------------------------------------")
        print("\t{}\t\t\t{}".format(s,ss))
        print("---------------------------------------------")