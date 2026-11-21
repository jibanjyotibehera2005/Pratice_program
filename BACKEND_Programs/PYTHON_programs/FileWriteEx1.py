#FileWriteEx1.py
sno=300
sname="Ritche"
marks=25.17  # sno,sname,marks are Called Objects--Resides in Main Memory
#save the above Objects data into File
with open("E:\\KVR-PYTHON-4PM\\FILES\\stud1.data","a") as fp:
    fp.write(str(sno)+"\t")
    fp.write(sname+"\t")
    fp.write(str(marks)+"\n")
    print("Data Saved in File Successfully")
