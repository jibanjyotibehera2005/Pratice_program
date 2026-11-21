#Program for Extract the  Names and  Mails from File where Text Data Present.
#ExtractNamesMailsEx2.py
import re
with open("E:\\KVR-PYTHON-4PM\\REG EXPR\\NOTES\\mails.data","r") as fp:
	filedata=fp.read()
sp1="[A-Z][a-z]+"
sp2=r"\S+@\S+"
NamesList=re.findall(sp1,filedata)
MailsList=re.findall(sp2,filedata)
print("-------------------------------------------------------------")
print("\t\tNames\t\tMails")
print("-------------------------------------------------------------")
for Names,Mails in zip(NamesList,MailsList):
	print("\t\t{}\t\t{}".format(Names,Mails))
print("-------------------------------------------------------------")
