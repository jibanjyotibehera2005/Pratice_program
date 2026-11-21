#Program for Demonstrating the Functionality of Closure
#ClosureEx6.py
import calendar
def   yearval(year=2026): #Outer Function  OR Enclosing Function
	mon=1 # Local Variable of Outer Function and global variable for Inner Function
	def monthval(): # Inner Function  OR  Enclosed Function--Closure
		nonlocal mon
		print(calendar.month(year,mon))
		mon=mon+1
		print("---------------------------------------------")
	return monthval

#Main Program
monv=yearval()
monv()
monv()
