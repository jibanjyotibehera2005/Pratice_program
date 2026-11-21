#program for Validating the Name
#NameValidationEx.py
while(True):
    name=input("Enter Your Name:") # Guido Van2 Rossum
    if(name.isspace()):
        print("\tDon't Enter Only Spaces for Ur Name-try again")
    else:
        words=name.split() # [Guido, Van2,Rossum]
        if(len(words)==0):
            print("\tU Must UR Name-try again")
        else:
            res=True
            for word in words:
                if(not word.isalpha()):
                    res=False
                    break
            if(res):
                print("Ur Name="," ".join(words))
                break
            else:
                print("\t{} is Invalid name-try again".format(name))


