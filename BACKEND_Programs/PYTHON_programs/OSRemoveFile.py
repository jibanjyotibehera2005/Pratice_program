#Program for Removing the File Name
#OSRemoveFile.py
import os
try:
    os.remove("rossum.png")
    print("File Removed")
except FileNotFoundError:
    print("File Does Not Exist")