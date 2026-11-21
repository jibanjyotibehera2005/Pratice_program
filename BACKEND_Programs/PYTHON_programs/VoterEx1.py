#Program for accepting Age of Citizen and Decide
# Whether It is Eliguble to Vote OR Not
#VoterEx1.py
age=int(input("Enter UR Age:"))
if(age>=18):
    print("\t{} Years Citizen is Eligible to Vote".format(age))
else:
    print("\t{} Years Citizen is Not Eligible to Vote-try again".format(age))

