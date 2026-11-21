#program for Creating CSV File By using csv.writer()---7 Steps
#CSVWriteEx1.py
import csv #Step-1
colnames=["PID","PNAME","PRICE"] #Step-2
records=[[1000,"Cadburry",100.00],
        [2000,"KitKat",20.00],
        [3000,"Mango Byte",10.00],
        [4000,"Chaco Pie",30.00],
        [5000,"Amol",50.00]]   #Step-3
with open("E:\\KVR-PYTHON-4PM\\CSV\\product.csv","w",newline="") as fp: #Step-4
    csvwr=csv.writer(fp)  # Here csvwr is an object of <class,csv.writer>--Step-5
    #here csvwr contains Two Functions 1. writerow()  2. writerows()
    csvwr.writerow(colnames) #step-6
    csvwr.writerows(records) #step-7
    print("CSV FILE Created--verify")


