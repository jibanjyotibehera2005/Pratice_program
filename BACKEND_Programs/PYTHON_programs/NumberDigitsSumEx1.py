#Program for accepting a Number and Finding Its Digits sum
#NumberDigitsSumEx1.py
num=int(input("Enter A Number: "))
if(num<=0):
    print("\t{} is Invalid".format(num))
else:
    s=0
    for dig in str(num):
        s=s+int(dig)
    print("sum_of_digits({})={}".format(num,s))