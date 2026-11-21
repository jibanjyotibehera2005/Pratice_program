#Program for Making Sub Threads to Join with Main Thread
#JoiningThreads.py
import threading,time
def welcome(sname):
	print("\t\tHi {}, welcome() executed By:{}".format(sname,threading.current_thread().name))
	print("\t\tSub Thread Going to Pause/Sleep for 6 Seconds")
	time.sleep(6)
	print("\t\tSub Thread Coming out-off Sleep after 6 Seconds")

#Main Program
print("----------------------------------------------------------------------------------------------")
print("Program Execution Started with:",threading.current_thread().name)
print("Initially, Total Number of Thread(s)=",threading.active_count())  # 1
print("----------------------------------------------------------------------------------------------")
t1=threading.Thread(target=welcome,args=("RS",))
t1.name="Rossum"
print("Execution Status before start()={}".format(t1.is_alive())) # False
#dispatch the sub thread
t1.start()
print("Now, Total Number of Thread(s)=",threading.active_count())  # 2
print("Execution Status After start()={}".format(t1.is_alive())) # True
t1.join()  # Makes the sub thread to Join with MainThread
print("Now, Total Number of Thread(s)=",threading.active_count())  # 1
print("Execution Status of sub therad After join()={}".format(t1.is_alive())) # False
print("----------------------------------------------------------------------------------------------")
print("Program Execution Ended with:",threading.current_thread().name)
print("----------------------------------------------------------------------------------------------")


