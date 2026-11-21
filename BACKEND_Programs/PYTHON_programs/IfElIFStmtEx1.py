#Program for accepting a Digits and Display Its Name
#IfElIFStmtEx1.py
d=int(input("Enter Any Digit:")) # d = 0 1 2 3 4 5 6 7 8 9
if(d==0):
    print("\t{} is Zero".format(d))
elif(d==1):
    print("\t{} is One".format(d))
elif(d==2):
    print("\t{} is Two".format(d))
elif(d==3):
    print("\t{} is Three".format(d))
elif(d==4):
    print("\t{} is Four".format(d))
elif(d==5):
    print("\t{} is Five".format(d))
elif(d==6):
    print("\t{} is Six".format(d))
elif(d==7):
    print("\t{} is Seven".format(d))
elif(d==8):
    print("\t{} is Eight".format(d))
elif(d==9):
    print("\t{} is Nine".format(d))
elif(d>9):
    print("\t{} is +VE NUMBER".format(d))
elif(d<0) and d in range(-1,-10,-1):
    print("\t{} is Negative Digit".format(d))
else:
    print("\t{} is Negative Number".format(d))
print("Program Execution Completed")