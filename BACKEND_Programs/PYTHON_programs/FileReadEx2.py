#program for Reading the Data from File--readlines
#FileReadEx2.py
try:
    with open("E:\\KVR-PYTHON-4PM\\FILES\\stud1.data","r") as fp:
        filedata=fp.readlines()
        print("-------------------------------")
        for record in filedata:
            print(record,end="")
        print("-------------------------------")
except FileNotFoundError:
    print("File Does Not Exist")