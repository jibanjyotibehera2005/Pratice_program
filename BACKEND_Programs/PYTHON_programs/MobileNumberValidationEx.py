#Program for validation of Mobile Number
#MobileNumberValidationEx.py
import re
while(True):
	mno=input("Enter Mobile Number:")
	if(len(mno)==10):
		res=re.search(r"\d{10}",mno )
		if(res!=None):
			print("\t{} is Valid Mobile Number".format(mno))
			break
		else:
			print("\t{} is Invalid Mobile Number--don't enter non-int type vals-try again".format(mno))
	else:
		print("\t{} is Invalid Mobile Number Length-Try Again".format(mno))