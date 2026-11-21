#program for Reading the Data from File--read()
#FileReadEx1.py
try:
    with open("E:\\KVR-PYTHON-4PM\\FILES\\stud1.data","r") as fp:
        filedata=fp.read()
        print("-------------------------------")
        print(filedata)
        print("-------------------------------")
except FileNotFoundError:
    print("File Does Not Exist")