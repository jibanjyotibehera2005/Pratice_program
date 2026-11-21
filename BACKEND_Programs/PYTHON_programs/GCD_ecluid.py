#progran for Finding GCD of TWO Numbers
#GCD_ecluid.py
a=int(input("Enter First Number for Finding GCD:"))
b=int(input("Enter Second Number for Finding GCD:"))
ta=a
tb=b
while(True):  # Infinite Loop
    r=a%b
    if(r==0):
        gcd=b
        break
    else:
        a=b
        b=r
print("GCD({},{})={}".format(ta,tb,gcd))
lcm=(ta*tb)/gcd
print("LCM({},{})={}".format(ta,tb,lcm))