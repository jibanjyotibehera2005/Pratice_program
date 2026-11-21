#Program for accepting any Value and Decide whether It it is Magic Number or not
#MagicNumberEx.py
def getN():
    return int(input("Enter Any Integer Value:"))
def decidemagic():
    n=getN()
    res=n**2
    if(str(res)[-len(str(n)):]==str(n)):
        print("\t{} is Magic Number".format(n))
    else:
        print("\t{} is not Magic Number".format(n))
#main Program
decidemagic()

