#Program for accepting a Digits and Display Its Name
#DigitEx1.py
d={0:"ZERO",1:"ONE",2:"TWO",3:"THREE",4:"FOUR",5:"FIVE",6:"SIX",7:"SEVEN",8:"EIGHT",9:"NINE"}
dig=int(input("Enter any Digit:"))
val=d.get(dig)  if d.get(dig)!=None else "+VE Number" if dig>9 else "-VE Digit" if dig<0 and dig in range(-1,-10,-1) else "-VE Number"
print("{} is {}".format(dig,val))
