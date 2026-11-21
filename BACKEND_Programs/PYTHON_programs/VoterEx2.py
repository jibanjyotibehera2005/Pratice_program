#Program for accepting Age of Citizen and Decide
# Whether It is Eliguble to Vote OR Not
#VoterEx2.py
while(True):
    age=int(input("Enter UR Age:"))
    if(age>=18):
        print("\t{} Years Citizen is Eligible to Vote".format(age))
        break
    else:
        print("\t{} Years Citizen is Not Eligible to Vote-try again".format(age))

