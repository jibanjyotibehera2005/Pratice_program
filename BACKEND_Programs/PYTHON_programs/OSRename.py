#Program for Renaming a Folder
#OSRename.py
import os
try:
    os.rename("python","HYDERABAD")
    print("Folder Renamed")
except FileNotFoundError:
    print("Source File Not Found")