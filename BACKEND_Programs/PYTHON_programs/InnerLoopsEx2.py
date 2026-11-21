#Program for Demonstrating the Functionality of Inner Loops
# --while loop in while loop
#InnerLoopsEx2.py
i=1
while(i<=5):#Outer Loop
    print("===================================")
    print("Outer Loop-Val of i=",i)
    print("===================================")
    j=1
    while(j<=3):#Inner Loop
        print("\tInner Loop-Val of j=",j)
        j=j+1
    else:
        i=i+1
        print("\tI am out-off Inner loop-going to outer loop")
        print("-------------------------------------------------")
else:
   print("\tI am out-off Outer loop")