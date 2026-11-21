#Program for Swapping OR Interchanging Any Two Integer-Logic-5
#ArithmeticOpEx7.py
a=int(input("Enter Val of a: "))
b=int(input("Enter Val of b: "))
print("-"*50)
print("\tOriginal Value of a={}".format(a))
print("\tOriginal Value of b={}".format(b))
print("-"*50)
#Swapping Logic
a=a^b # Bitwise XOR Operator (^)
b=a^b # Bitwise XOR Operator (^)
a=a^b # Bitwise XOR Operator (^)
print("\tSwapped Value of a={}".format(a))
print("\tSwapped Value of b={}".format(b))
print("-"*50)
