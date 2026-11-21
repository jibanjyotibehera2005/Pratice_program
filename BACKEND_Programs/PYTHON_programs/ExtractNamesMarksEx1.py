#Program for Extract the  Name and  Marks from Given Text.
#ExtractNamesMarksEx1.py
import re
gd="Rossum is the author of python and got 55 marks,Ritch is the author of c and got 65 marks,Gosling is the author of java and got 25 marks and Travis is the author of numpy and got 75 marks and Hunter is the author of matplotlib and got 52 marks and Kinney is the author of pandas and got 85 marks"
sp1="[A-Z][a-z]+"
sp2=r"\d{2}"
NamesList=re.findall(sp1,gd)
MarksList=re.findall(sp2,gd)
print("-------------------------------------------------------------")
print("\t\tNames\t\tMarks")
print("-------------------------------------------------------------")
for Names,Marks in zip(NamesList,MarksList):
	print("\t\t{}\t\t{}".format(Names,Marks))
print("-------------------------------------------------------------")
