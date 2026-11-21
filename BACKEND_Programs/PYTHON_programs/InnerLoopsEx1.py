#Program for Demonstrating the Functionality of Inner Loops--for loop in for loop
#InnerLoopsEx1.py
for i in range(1,6):#Outer Loop
    print("===================================")
    print("Outer Loop-Val of i=",i)
    print("===================================")
    for j in range(1,4):#Inner Loop
        print("\tInner Loop-Val of j=",j)
    else:
        print("\tI am out-off Inner loop-going to outer loop")
        print("-------------------------------------------------")
else:
   print("\tI am out-off Outer loop")