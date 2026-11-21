#Program for Showing the Internal Flow of Default Thread  with time
#DefaultThreadFlowWithTime.py
import threading,time
def  squares(lst):
	for val in lst:
		print("\t{}---->Square({})={}".format(threading.current_thread().name,val,val**2))
		time.sleep(1)
def  cubes(lst):
	for val in lst:
		print("\t{}---->Cube({})={}".format(threading.current_thread().name,val,val**3))
		time.sleep(1)

#Main Program
bt=time.time()
print("Main Program Execution Started By:",threading.current_thread().name)
print("-----------------------------------------------------------------------")
lst=[10,12,16,-17,19,23,4,15,18]
squares(lst)
print("-----------------------------------------------------------------------")
cubes(lst)
print("-----------------------------------------------------------------------")
print("Main Program Execution Ended By:",threading.current_thread().name)
et=time.time()
print("TOTAL EXECUTION TIME BY DEFAULT THREAD=",et-bt)


