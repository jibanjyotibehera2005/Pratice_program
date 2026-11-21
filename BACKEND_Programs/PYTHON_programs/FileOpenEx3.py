#FileOpenEx3.py
try:
    with open("kvr1.data","r+") as fp:
        print("----------------------------------")
        print("File Opened in Read Mode")
        print("Type of fp=", type(fp))
        print("\tName of the File=",fp.name)
        print("\tFile Mode=", fp.mode)
        print("\tIs File Readable?=",fp.readable())
        print("\tIs File Writable?=",fp.writable())
        print("\tIs File Closed?=", fp.closed)
        print("----------------------------------")
    print("i am from out-off with open as Indentation")
    print("\tIs File Closed?=", fp.closed)
except FileNotFoundError:
    print("File Does Not Exist")
