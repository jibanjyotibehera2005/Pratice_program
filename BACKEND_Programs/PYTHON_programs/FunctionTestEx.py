#FunctionTestEx.py
#welcome("Hunter")-------Gives NameError
def welcome(name):  #Function Definition
    print("\tHi {}, Welcome to Functions Classes".format(name))

#Main Program
print("Line-6:I am from main Program--Started")
welcome("Rossum") # Function Call
welcome("Travis") # Function Call
welcome("Miller") # Function Call
print("Line-8:I am from main Program--Ended")