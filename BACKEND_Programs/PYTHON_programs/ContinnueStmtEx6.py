#program for accepting List of Numerical Values
#and Extract Only +VE Values
#ContinnueStmtEx6.py
nov=int(input("Enter How Many Values u Have:"))
if(nov<=0):
    print("\t{} is Invalid Input".format(nov))
else:
    lst=list() # Empty List
    for i in range(1,nov+1):
        val=float(input("Enter {} Value:".format(i)))
        lst.append(val)
    else:
        print("List of Values=",lst)# [10.0, -20.0, 30.0, -40.0, 50.0, -60.0]
        #Code for Getting +VE Values
        pslist=[] # Create an empty list
        for val in lst:
            if(val<0):
                continue
            pslist.append(val)
        else:
            print("List of +VE Values=",pslist)
            #Code for Geting -VE Values
            nglist=[]
            for val in lst:
                if val>0:
                    continue
                nglist.append(val)
            else:
                print("List of -VE Values=",nglist)

