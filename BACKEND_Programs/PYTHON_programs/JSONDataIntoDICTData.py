#program for Converting JSON Data into Dict Data--json.loads()
#JSONDataIntoDICTData.py
import json
jsondata='{"sno":"100","name":"Rossum","marks":"45.67"}'
print("-------------------------------------------------------")
print("Json Data={} Type={}".format(jsondata,type(jsondata)))
print("-------------------------------------------------------")
dictobj=json.loads(jsondata)
print("Dict Data={}  Type={}".format(dictobj,type(dictobj)))
print("-------------------------------------------------------")
for k,v in dictobj.items():
    print("\t{}--->{}".format(k,v))
