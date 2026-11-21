#program for Demonstrating Random Access File
#RandomAccessFileEx.py
with open("info.txt","r") as fp:
    print("Initially FP Points to:",fp.tell())# 0
    filedata=fp.read(5)
    print("File Data=",filedata)
    print("Now FP Points to:", fp.tell())  #5
    print("----------------------------------")
    filedata = fp.read(5)
    print("File Data=", filedata) #  Van
    print("Now FP Points to:", fp.tell())  # 10
    print("----------------------------------")
    filedata = fp.read(6)
    print("File Data=", filedata)  #Rossum
    print("Now FP Points to:", fp.tell())  # 16
    print("----------------------------------")
    filedata = fp.read()
    print("File Data=", filedata)  # Rossum
    print("Now FP Points to:", fp.tell())  # 308
    print("----------------------------------")
    filedata = fp.read()
    print("File Data=", filedata)  #
    print("Now FP Points to:", fp.tell())  # 308
    print("----------------------------------")
    #Re-Set the file pointer to the Index 10 by using filepointer.seek(Index)
    fp.seek(10)
    print("Now FP Points to:", fp.tell())  # 10
    filedata = fp.read(6)
    print("File Data=", filedata)  # Rossum
    print("Now FP Points to:", fp.tell())  # 16
    print("----------------------------------")
    # Re-Set the file pointer to the Starting Index  by using filepointer.seek(Index)
    fp.seek(0)
    print("Now FP Points to:", fp.tell())  # 0
    filedata = fp.read(16)
    print("File Data=", filedata)  # Guido Van Rossum
    print("Now FP Points to:", fp.tell())  # 16
    print("----------------------------------")


