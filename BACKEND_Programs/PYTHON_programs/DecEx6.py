#Program for accepting a Line fo Text and Convert them into Upper Case and Lower Case
#By using Decorators (don't use upper() and lower()  )
#DecEx6.py
def tolower(concase):
	def convertcase():
		line,uc=concase()
		lc=""
		for ch in line:  # Customized Code for Converting Upper Case into Lower Case
			if(ord(ch) in range(65,91)):
				lc=lc+chr(ord(ch)+32)
			else:
				lc=lc+ch
		return line,uc,lc
	return convertcase
def toupper(gl):
	def convertcase():
		line=gl()
		uc=""
		for ch in line:
			if(ord(ch) in range(97,123)):   # Customized Code for Converting Lower Case into upper Case
				uc=uc+chr(ord(ch)-32)
			else:
				uc=uc+ch
		return line,uc
	return convertcase

@tolower			#Internally Taken as  tolower(toupper(getline))
@toupper			#Internally Taken as toupper(getline)
def  getline():
	return input("Enter Line of Text:")

#Main Program
line,uc,lc=getline()
print("Gievn Line=",line)
print("Upper Case=",uc)
print("Lower Case=",lc)