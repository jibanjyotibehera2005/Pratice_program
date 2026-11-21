#Program for accepting a Line fo Text and Convert them into Upper Case and Lower Case
#By using Decorators
#DecEx5.py
def tolower(concase):
	def convertcase():
		line,uc=concase()
		lc=line.lower()
		return line,uc,lc
	return convertcase
def toupper(gl):
	def convertcase():
		line=gl()
		uc=line.upper()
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