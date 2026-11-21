#program for Showing Dead Lock Elimination--Object Oriented Programming Approach
#DeadLockEliminationOOPEx2.py
import threading,time
class MulTable:
	@classmethod
	def getLock(cls):
		cls.L=threading.Lock()   #Step-1:Create an Object of Lock Class--L is Called Class Level Data Member
	def __init__(self,n):
		self.n=n
	def table(self):
		#Step-2: Aquire the Lock
		MulTable.L.acquire()
		print("-----------------------------------------------------------------------------")
		if(self.n<=0):
			print("\t{}--> {} is Invalid Input".format(threading.current_thread().name,self.n))
		else:
				for i in range(1,11):
					print("{}---> {}  x {} = {}".format(threading.current_thread().name,self.n,i,self.n*i))
					time.sleep(0.0000000000000000000000000000000001)
		print("-----------------------------------------------------------------------------")
		#Step-3: Release Lock
		MulTable.L.release()

#Main Program
MulTable.getLock()  
#Create FOUR Sub Threads
t1=threading.Thread(target=MulTable(4).table)
t1.name="Bindu"
t2=threading.Thread(target=MulTable(14).table)
t2.name="Bhavana"
t3=threading.Thread(target=MulTable(-7).table)
t3.name="Bhayava"
t4=threading.Thread(target=MulTable(17).table)
t4.name="Nandhini"
#Dispatch the sub threads
t1.start()
t2.start()
t3.start()
t4.start()

	