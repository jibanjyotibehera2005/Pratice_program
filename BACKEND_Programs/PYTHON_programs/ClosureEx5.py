#Program for Demonstrating the Functionality of Closure
#ClosureEx5.py
import calendar
def   yearval(year=2026): #Outer Function
	def monthval(mon): # Inner Function--Closure
		print(calendar.month(year,mon))
		print("---------------------------------------------")
	return monthval

#Main Program
monval=yearval()
for mv in range(1,13):
	monval(mv)
