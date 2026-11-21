#FileOpenEx4.py
try:
    with open("FileOpenEx5.py","x") as fp:
        print("----------------------------------")
        print("File Created and Opened Exlusively in Write Mode")
        print("Type of fp=", type(fp))
        print("\tName of the File=",fp.name)
        print("\tFile Mode=", fp.mode)
        print("\tIs File Readable?=",fp.readable())
        print("\tIs File Writable?=",fp.writable())
        print("\tIs File Closed?=", fp.closed)
        print("----------------------------------")
    print("i am from out-off with open as Indentation")
    print("\tIs File Closed?=", fp.closed)
except FileExistsError:
    print("\tFile already exists")