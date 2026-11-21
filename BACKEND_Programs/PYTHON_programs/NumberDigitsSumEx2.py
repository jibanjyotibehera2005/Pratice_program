#Program for accepting a Number and Finding Its Digits sum
#NumberDigitsSumEx1.py
num=int(input("Enter A Number: "))  # 2389
if(num<=0):
    print("\t{} is Invalid".format(num))
else:
    tnum=num
    s=0
    while(num>0):
        dig=num%10
        s=s+dig
        num=num//10
    else:
        print("sum_of_digits({})={}".format(tnum,s))