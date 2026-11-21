#Program for Showing the Internal Flow of Default Thread
#DeafultThreadInternalFlow.py
import threading
def  welcome():
	print("\twelcome()  executed by:{}".format(threading.current_thread().name))
def  hello():
	print("\thello()  executed by:{}".format(threading.current_thread().name))
def  hi():
	print("\thi()  executed by:{}".format(threading.current_thread().name))

#main Program
print("Main Program Execution Started By:",threading.current_thread().name)
print("-----------------------------------------------------------------------")
welcome()
print("-----------------------------------------------------------------------")
hello()
print("-----------------------------------------------------------------------")
hi()
print("-----------------------------------------------------------------------")
print("Main Program Execution Ended By:",threading.current_thread().name)
print("-----------------------------------------------------------------------")
