#Program for Counting Total Number of Threads 
#CountThreads.py
import threading,time
def welcome(sname):
	print("\t\tHi {}, welcome() executed By:{}".format(sname,threading.current_thread().name))
	time.sleep(2)
#Main Program
print("----------------------------------------------------------------------------------------------")
print("Program Execution Started with:",threading.current_thread().name)
print("Initially, Total Number of Thread(s)=",threading.active_count())  # 1
print("----------------------------------------------------------------------------------------------")
t1=threading.Thread(target=welcome,args=("RS",))
t1.name="Rossum"
print("Sub Thread Name={}  Execution Status before start()={}".format(t1.name,t1.is_alive()))
#dispatch the sub thread
t1.start()
print("Now, Total Number of Thread(s)=",threading.active_count())#2
print("Sub Thread Name={}  Execution Status after start()={}".format(t1.name,t1.is_alive()))
print("----------------------------------------------------------------------------------------------")
print("Program Execution Ended with:",threading.current_thread().name)
print("----------------------------------------------------------------------------------------------")


