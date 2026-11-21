#program for Adding New Record to the existing  CSV File
# By using csv.writer()
#CSVWriteEx1.py
import csv #Step-1
try:
    record=[7000,"GoodDay",40.00] #Step-2
    with open("E:\\KVR-PYTHON-4PM\\CSV\\product.csv","a",newline="") as fp: #Step-3
        csvwr=csv.writer(fp)  # Here csvwr is an object of <class,csv.writer>--Step-4
        #here csvwr contains Two Functions 1. writerow()  2. writerows()
        csvwr.writerow(record) #step-5
        print("New Record added to CSV FILE--verify")
except PermissionError:
    print("U Must Close the Existing File")

