#Program for Showing the Internal Flow of Sub Threads along with Default Thread  with time
#ObjectOrientedApproachEx3.py
import threading,time   #Step-1
class SqNumbers: #step-2
	def __init__(self,lst):
		self.lst=lst
	def  squares(self):  #Step-3
		for val in self.lst:
			print("\t{}---->Square({})={}".format(threading.current_thread().name,val,val**2))
			time.sleep(1)
class CbNumbers:	
	def __init__(self,lst):
		self.lst=lst
	def  cubes(self):  #Sep-3
		for val in self.lst:
			print("\t{}---->Cube({})={}".format(threading.current_thread().name,val,val**3))
			time.sleep(1)

#Main Program
bt=time.time()
print("Main Program Execution Started By:",threading.current_thread().name)
print("-----------------------------------------------------------------------")
lst=[10,12,16,-17,19,23,4,15,18]
t1=threading.Thread(target=SqNumbers(lst).squares ) #Step-4
t2=threading.Thread(target=CbNumbers(lst).cubes)  #Step-4
t1.name="Dharma"
t2.name="Vibhav"
#dispatch the sub threads--Step-4
t1.start()    
t2.start()
#Join the sub threads with MainThread
t1.join()
t2.join()
print("-----------------------------------------------------------------------")
print("Main Program Execution Ended By:",threading.current_thread().name)
et=time.time()
print("TOTAL EXECUTION TIME BY SUB THREADs=",et-bt)


