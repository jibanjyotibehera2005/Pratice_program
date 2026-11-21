#Program for Saving the Dict Object Data to the JSON File--json.dump()
#DictObjDataToJsonFile.py
import json
print("-------------------------------------------------------")
dictobj={'sno': '100', 'name': 'Rossum', 'marks': '45.67'}
print("Dict Data={}  Type={}".format(dictobj,type(dictobj)))
print("-------------------------------------------------------")
with open("E:\\KVR-PYTHON-4PM\\JSON\\student.json",'w') as fp:
    json.dump(dictobj,fp)
print("JSON File Created and Dict Data Saved--Verify")
