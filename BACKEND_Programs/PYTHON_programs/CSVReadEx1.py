#Program for Reading the Records from CSV File with csv.reader() in Tabular Format
#CSVReadEx1.py
import csv
with open("E:\\KVR-PYTHON-4PM\\CSV\\product.csv","r") as fp:
    csvr=csv.reader(fp) # Here csvr is an object of <class, _csv.reader>
    print("----------------------------------------------")
    for record in csvr: # here record is type <class, list>
        for val in record:
            print("\t{}".format(val),end="\t")
        print()
    print("----------------------------------------------")





