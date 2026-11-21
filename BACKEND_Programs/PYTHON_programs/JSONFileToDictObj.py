#Program for Reading JSON File Data into Dict Object--json.load()
#JSONFileToDictObj.py
import json
try:
    with open("E:\\KVR-PYTHON-4PM\\JSON\\student.json","r") as fp:
        dictobj=json.load(fp)
        for k,v in dictobj.items():
            print("\t{}--->{}".format(k,v))
except FileNotFoundError:
    print("JSON Files Does Not Exist")