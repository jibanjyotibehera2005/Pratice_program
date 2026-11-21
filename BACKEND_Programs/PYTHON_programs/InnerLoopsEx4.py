#Program for Demonstrating the Functionality of Inner Loops
# --while loop in for loop
#InnerLoopsEx4.py
for i in range(1,6):#Outer Loop
    print("===================================")
    print("Outer Loop-Val of i=",i)
    print("===================================")
    j=1
    while(j<=3):#Inner Loop
        print("\tInner Loop-Val of j=",j)
        j=j+1
    else:
        print("\tI am out-off Inner loop-going to outer loop")
        print("-------------------------------------------------")
else:
   print("\tI am out-off Outer loop")