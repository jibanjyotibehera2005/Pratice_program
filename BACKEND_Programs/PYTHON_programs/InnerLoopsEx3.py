#Program for Demonstrating the Functionality of Inner Loops
# --for loop in while loop
#InnerLoopsEx3.py
i=5
while(i>=1):#Outer Loop
    print("===================================")
    print("Outer Loop-Val of i=",i)
    print("===================================")
    for j in range(3,0,-1):#Inner Loop
        print("\tInner Loop-Val of j=",j)
    else:
        i=i-1
        print("\tI am out-off Inner loop-going to outer loop")
        print("-------------------------------------------------")
else:
   print("\tI am out-off Outer loop")