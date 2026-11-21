#Program for Listing the Python Files
#OSListFilesEx3.py
import os
try:
    FolderName=input("Enter UR Folder with Complete Path:")
    files=os.listdir(FolderName)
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