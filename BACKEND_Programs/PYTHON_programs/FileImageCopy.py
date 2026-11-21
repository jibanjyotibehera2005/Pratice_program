#Program for Copying the content of one Image File into another File
#FileImageCopy.py
def imagecopy():
    try:
        with open("D:\\KVR\\RS.png","rb") as rp:
            with open("rossum.png","wb") as wp:
                    #Read the Complete Data from Src File
                    srcfiledata=rp.read()
                    #write the src file data to the Destination file
                    wp.write(srcfiledata)
                    print("\tSource File Image Copied into Destination File ")
    except FileNotFoundError:
        print("Source Image File Does Not Exist ")

#Main Program
imagecopy()