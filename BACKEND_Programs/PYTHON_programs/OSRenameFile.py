#program for Renaming the File Name
#OSRenameFile.py
import os
try:
    os.rename(dst="info.txt",src="information.txt")
    print("File Renamed")
except FileNotFoundError:
    print("Source File Not Found")