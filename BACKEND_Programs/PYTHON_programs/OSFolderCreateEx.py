#program for Creating a Folder----os.mkdir()
#OSFolderCreateEx.py
import os
try:
    os.mkdir("PYTHON")
    print("Folder Created--verify")
except FileExistsError:
    print("Folder Already Exists")
except FileNotFoundError:
    print("Root Folder Does Not Found")


