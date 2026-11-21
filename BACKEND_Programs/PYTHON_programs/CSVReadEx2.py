#Program for Reading the Records from CSV File with csv.DictReader() in Dict Format
#CSVReadEx2.py
import csv
with open("E:\\KVR-PYTHON-4PM\\CSV\\product.csv","r") as fp:
    csvdwr=csv.DictReader(fp) # Here csvdwr is an object of <class, csv.DictReader>
    print("----------------------------------------------")
    for record in csvdwr:   # here record is type <class, dict>
       for k,v in record.items():
           print("\t{}--->{}".format(k,v))
       print("----------------------------------------------")





