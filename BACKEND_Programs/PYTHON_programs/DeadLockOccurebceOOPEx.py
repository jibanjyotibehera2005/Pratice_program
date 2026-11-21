#program for Showing Dead Lock Occurence--Object Oriented Programming Approach
#DeadLockOccurebceOOPEx.py
import threading,time
class MulTable:
	def table(self,n):
		print("-----------------------------------------------------------------------------")
		if(n<=0):
			print("\t{}--> {} is Invalid Input".format(threading.current_thread().name,n))
		else:
				for i in range(1,11):
					print("{}---> {}  x {} = {}".format(threading.current_thread().name,n,i,n*i))
					time.sleep(1)
		print("-----------------------------------------------------------------------------")

#Main Program
#Create FOUR Sub Threads
t1=threading.Thread(target=MulTable().table,args=(4,))
t1.name="Bindu"
t2=threading.Thread(target=MulTable().table,args=(14,))
t2.name="Bhavana"
t3=threading.Thread(target=MulTable().table,args=(7,))
t3.name="Bhayava"
t4=threading.Thread(target=MulTable().table,args=(17,))
t4.name="Nandhini"
#Dispatch the sub threads
t1.start()
t2.start()
t3.start()
t4.start()

	