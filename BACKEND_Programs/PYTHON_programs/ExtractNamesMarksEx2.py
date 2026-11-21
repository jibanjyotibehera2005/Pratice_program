#Program for Extract the  Names and  Marks from File where Text Data Present.
#ExtractNamesMarksEx2.py
import re
with open("E:\\KVR-PYTHON-4PM\\REG EXPR\\NOTES\\stud.info","r") as fp:
	filedata=fp.read()
sp1="[A-Z][a-z]+"
sp2=r"\d{2}"
NamesList=re.findall(sp1,filedata)
MarksList=re.findall(sp2,filedata)
print("-------------------------------------------------------------")
print("\t\tNames\t\tMarks")
print("-------------------------------------------------------------")
for Names,Marks in zip(NamesList,MarksList):
	print("\t\t{}\t\t{}".format(Names,Marks))
print("-------------------------------------------------------------")
