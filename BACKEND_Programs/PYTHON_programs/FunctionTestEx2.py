#FunctionTestEx2.py
def welcome(name):  #Function Definition
    print("\tHi {}, Welcome to Functions Classes".format(name))

#Main Program
if __name__ == '__main__':
    print("Line-6:I am from main Program--Started")
    welcome("Rossum")  # Function Call
    welcome("Travis")  # Function Call
    welcome("Miller")  # Function Call
    print("Line-8:I am from main Program--Ended")