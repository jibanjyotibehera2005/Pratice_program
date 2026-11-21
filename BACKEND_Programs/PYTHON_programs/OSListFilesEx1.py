#program for Listing the Files in Folder---os.listdir()
#OSListFilesEx1.py
import os
try:
    files=os.listdir("C:\\Users\\KVR\\4pm FILES")
    print("-------------------------------------------")
    print("Number of Files=",len(files))
    print("-------------------------------------------")
    for filename in files:
        print("\t{}".format(filename))
    print("-------------------------------------------")
except FileNotFoundError:
    print("File Not Found")