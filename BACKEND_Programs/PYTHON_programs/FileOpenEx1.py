#FileOpenEx1.py
try:
    fp=open("kvr1.data","r")
except FileNotFoundError:
    print("File Does Not Exist")
else:
    print("File Opened in Read Mode")
    print("Type of fp=", type(fp))
    print("\tIs File Closed?=",fp.closed)
finally:
    print("I am from Finally Block")
    try:
        fp.close()# Manual Closing
        print("\tIs File Closed?=", fp.closed)
    except NameError:
        print("\tFile ItSelf Not Opened--No Need to Close")