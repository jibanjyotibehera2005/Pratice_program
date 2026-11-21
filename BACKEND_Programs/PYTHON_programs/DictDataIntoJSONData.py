#Program for Converting Dict Data into JSON Data
#DictDataIntoJSONData.py
print("-------------------------------------------------------")
dictobj={'sno': '100', 'name': 'Rossum', 'marks': '45.67'}
print("Dict Data={}  Type={}".format(dictobj,type(dictobj)))
print("-------------------------------------------------------")
jsondata=str(dictobj)
print("Json Data={} Type={}".format(jsondata,type(jsondata)))
print("-------------------------------------------------------")