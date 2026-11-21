#program for Creating CSV File By using csv.DictWriter()--Dict in list
#CSVWriteEx1.py
import csv #Step-1
colnames=["PID","PNAME","PRICE"] #Step-2
records=[{"PID":1000,"PNAME":"Cadburry","PRICE":100.00},
         {"PID":2000,"PNAME":"KitKat","PRICE":20.00},
        {"PID":3000,"PNAME":"Mango Byte","PRICE":10.00},
        {"PID":4000,"PNAME":"Chaco Pie","PRICE":30.00},
        {"PID":5000,"PNAME":"Amol","PRICE":50.00}]   #Step-3--Dict in list
with open("E:\\KVR-PYTHON-4PM\\CSV\\product1.csv","w",newline="") as fp: #Step-4
    csvdwr=csv.DictWriter(fp,fieldnames=colnames) #Step-5
    #here csvdwr is an object of <class,csv.DictWriter>
    #csvdwr object contains 2 Functions: 1) writeheader() 2. writerows() 3. writerow()
    csvdwr.writeheader() #Step-6
    csvdwr.writerows(records)#Step-7
    print('NEW CSV File Created with Dict Data--verify')


