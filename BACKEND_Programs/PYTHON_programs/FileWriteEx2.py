#Program for Reading Student Data from KBD and save them file
#FileWriteEx2.py
while(True):
    print("--------------------------------------")
    sno=int(input("Enter Student Number:"))
    sname=input("Enter Student Name:")
    marks=float(input("Enter Student Marks:"))  # sno,sname,marks are Called Objects--Resides in Main Memory
    print("--------------------------------------")
    #save the above Objects data into File
    with open("E:\\KVR-PYTHON-4PM\\FILES\\stud1.data","a") as fp:
        fp.write(str(sno)+"\t")
        fp.write(sname+"\t")
        fp.write(str(marks)+"\n")
        print("Data Saved in File Successfully")
        print("--------------------------------------")
        ch=input("Do u want to insert Another Record(yes/no):")
        if(ch.lower()=="no"):
            print("Thx for using Program")
            break



