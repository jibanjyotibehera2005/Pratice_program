#program for Reading Employee Records from File
# By using UnPickling Process
#EmpUnPick.py
import pickle
def reademprecords():
    with open("emp.pick","rb") as fp:
        print("-------------------------------------------")
        while(True):
            try:
                record = pickle.load(fp)
                for val in record:
                    print("\t{}".format(val),end="\t")
                print()
            except EOFError:
                print("-------------------------------------------")
                break

#main program
reademprecords()
