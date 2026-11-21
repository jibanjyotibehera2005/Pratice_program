#Program for Demonstrating  the Local and Global Variables
#GlobalLocalVarEx4.py
def   learnAI():
	sub1="AI"
	print("\tTo Develop '{}' Based Applications, we Use '{}' Lang".format(sub1,lang))
def   learnML():
	sub2="ML"
	print("\tTo Develop '{}' Based Applications, we Use '{}' Lang".format(sub2,lang))

#Main Program
#learnAI()  # Function Call--here can can't access global Variable 'lang' bcoz It is Defined After Function Call
lang="PYTHON"  # Here lang is Called Global Variable
learnML() # Function Calls
