#Program for Accepting the Message / Data from Key Board
# Continuously and save that Message to the file.
#FileWriteEx4.py
def savedata():
    with open("info.txt","a") as fp:
        print("Enter UR Message(Press @ to stop):")
        while(True):
            kbdata=input()
            if kbdata!="@":
                fp.write(kbdata+"\n")
            else:
                print("Data Written to the File ")
                break
#Main Program
savedata() # Function Call