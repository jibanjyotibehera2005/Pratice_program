#Program for Removing the Folder Name---os.rmdir()
#OSRemoveFolder.py
import os
try:
    os.rmdir("C:\\APPLE")
    print("Folder Removed--verify")
except FileNotFoundError:
    print("Folder Does not Exist")
except OSError:
    print("Ensure that folder must be empty")