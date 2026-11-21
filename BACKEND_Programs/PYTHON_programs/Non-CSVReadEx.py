#Program for Reading the Data from CSV File
# by using TextIOWrapper
#Non-CSVReadEx.py
with open("E:\\KVR-PYTHON-4PM\\CSV\\employee.csv","r") as fp:
    csvfiledata=fp.read()
    print("----------------------------------")
    print(csvfiledata)
    print("----------------------------------")