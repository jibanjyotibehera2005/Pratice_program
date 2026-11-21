#MapEx8.py
print("Enter List of Values Separated by Comma for First List")
lst1=list(map(float,input().split(",")))
print("Enter List of Values Separated by Comma for Second List")
lst2=list(map(float,input().split(",")))
if(len(lst1)>len(lst2)):
    for i in range(len(lst1)-len(lst2)):
        lst2.append(0.0)
elif(len(lst2)>len(lst1)):
    for i in range(len(lst2)-len(lst1)):
        lst1.append(0.0)

lst3=list(map(lambda k,v:k+v,lst1,lst2))
print("----------------------------------------------")
print("\tList1\t\tList2\t\tList3")
print("----------------------------------------------")
for old1,old2,new in zip(lst1,lst2,lst3):
    print("\t{}\t\t\t{}\t\t{}".format(old1,old2,new))
print("----------------------------------------------")
