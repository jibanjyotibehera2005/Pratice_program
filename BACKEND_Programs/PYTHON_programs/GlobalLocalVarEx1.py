#Program for Demonstrating  the Local and Global Variables
#GlobalLocalVarEx1.py
def   learnAI():
	sub1="AI"
	print("\tTo Develop '{}' Based Applications, we Use '{}' Lang".format(sub1,lang))
def   learnML():
	sub2="ML"
	print("\tTo Develop '{}' Based Applications, we Use '{}' Lang".format(sub2,lang))

#Main Program
lang="PYTHON"  # Here lang is Called Global Variable
learnAI()  # Function Calls
learnML() # Function Calls
