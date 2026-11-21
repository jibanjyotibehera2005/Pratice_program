#Program for Copying the content of one File into another File
#FileContentCopy.py
def filecopy():
    srcfile=input("Enter Source File Name:")
    with open(srcfile,"rt") as rp:
        dstfile=input("Enter Destination File Name:")
        try:
            with open(dstfile,"at") as wp:
                #Read the Complete Data from Src File
                srcfiledata=rp.read()
                #write the src file data to the Destination file
                wp.write(srcfiledata)
                print("\tSource File Data Copied into Destination File ")
        except FileNotFoundError:
            print("Source File Does Not Exist ")
#Main Program
filecopy() # Function Call