#Program for Read and display the content of any File
#FileReadEx3.py
def  displayfiledata():
    try:
        filename=input("Enter File Name:")
        with open(filename,"r") as fp:
            filedata=fp.read()
            print("-"*50)
            print(filedata)
            print("-" * 50)
    except FileNotFoundError:
        print("File Does Not Exist")

#Main Program
displayfiledata()