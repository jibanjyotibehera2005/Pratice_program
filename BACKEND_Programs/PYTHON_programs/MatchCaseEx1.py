#program for Implementing All Arithmetic Operations by using match case
#MatchCaseEx1.py
print("="*50)
print("\t\tArithmetic Operations")
print("="*50)
print("\t\t1. Addition")
print("\t\t2. Subtraction")
print("\t\t3. Multiplication")
print("\t\t4. Division")
print("\t\t5. Floor Division")
print("\t\t6. Modulo Division")
print("\t\t7. Exponentiation")
print("\t\t8. Exit")
print("="*50)
ch=int(input("Enter UR Choice:"))
match(ch):
    case 1:
        print("\t\tEnter Two Numerical Values for Addition")
        a,b=float(input()),float(input())
        print("\t\tSum({},{})={}".format(a,b,a+b))
    case 2:
        print("\t\tEnter Two Numerical Values for Substraction")
        a, b = float(input()), float(input())
        print("\t\tSub({},{})={}".format(a, b, a - b))
    case 3:
        print("\t\tEnter Two Numerical Values for Multiplication")
        a, b = float(input()), float(input())
        print("\t\tMul({},{})={}".format(a, b, a * b))
    case 4:
        print("\t\tEnter Two Numerical Values for Division")
        a, b = float(input()), float(input())
        print("\t\tDiv({},{})={}".format(a, b, a / b))
    case 5:
        print("\t\tEnter Two Numerical Values for Floor Division")
        a, b = float(input()), float(input())
        print("\t\tFloorDiv({},{})={}".format(a, b, a // b))
    case 6:
        print("\t\tEnter Two Numerical Values for Mod Division")
        a, b = float(input()), float(input())
        print("\t\tMod({},{})={}".format(a, b, a % b))
    case 7:
        a, b = float(input("Enter Base:")), float(input("Enter Power:"))
        print("\t\tpow({},{})={}".format(a, b, a ** b))
    case 8:
        print("\t\tThx for using program")
        exit()
    case _:
        print("\t\tUR Selection of Operation Wrong-try again")
print("Program Execution Completed")