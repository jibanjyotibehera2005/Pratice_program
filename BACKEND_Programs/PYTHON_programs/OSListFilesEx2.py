#Program for Listing the Python Files
#OSListFilesEx2.py
import os
try:
    files=os.listdir("C:\\Users\\KVR\\4pm FILES")
    print("-------------------------------------------")
    print("Number of Files=",len(files))
    print("-------------------------------------------")
    nop=0
    for filename in files:
        if(filename[-3:]==".py"):
            print("\t{}".format(filename))
            nop=nop+1
    print("-------------------------------------------")
    print("Number of Python Files=",nop)
    print("-------------------------------------------")
except FileNotFoundError:
    print("File Not Found")