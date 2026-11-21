#Program for Showing the Internal Flow of Sub Threads with Default Thread
#SubThreadsInternalFlow.py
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
#Create Three Sub Threads
t1=threading.Thread(target=welcome) # here t1 is an thread object--called sub thread--default name is Thread-1
t2=threading.Thread(target=hello) ## here t2 is an thread object--called sub thread--default name is Thread-2
t3=threading.Thread(target=hi)# here t3 is an thread object--called sub thread--default name is Thread-3
#dispatch the sub threads
t1.start()
t2.start()
t3.start()
#-----------------------------------
t1.join()
t2.join()
t3.join()
print("Main Program Execution Ended By:",threading.current_thread().name)
print("-----------------------------------------------------------------------")

