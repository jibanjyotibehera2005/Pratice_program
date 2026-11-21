#program for Showing Dead Lock Elimination--Object Oriented Programming Approach
#DeadLockEliminationOOPEx1.py
import threading,time
class MulTable:
	def table(self,n):
		#Step-2: Aquire the Lock
		L.acquire()
		print("-----------------------------------------------------------------------------")
		if(n<=0):
			print("\t{}--> {} is Invalid Input".format(threading.current_thread().name,n))
		else:
				for i in range(1,11):
					print("{}---> {}  x {} = {}".format(threading.current_thread().name,n,i,n*i))
					time.sleep(0.0000000000000000000000000000000001)
		print("-----------------------------------------------------------------------------")
		#Step-3: Release Lock
		L.release()

#Main Program
#Step-1:Create an Object of Lock Class
L=threading.Lock()
#Create FOUR Sub Threads
t1=threading.Thread(target=MulTable().table,args=(4,))
t1.name="Bindu"
t2=threading.Thread(target=MulTable().table,args=(14,))
t2.name="Bhavana"
t3=threading.Thread(target=MulTable().table,args=(-7,))
t3.name="Bhayava"
t4=threading.Thread(target=MulTable().table,args=(17,))
t4.name="Nandhini"
#Dispatch the sub threads
t1.start()
t2.start()
t3.start()
t4.start()

	