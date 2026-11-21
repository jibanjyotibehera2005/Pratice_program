#Program for Getting the Execution Status (True / False) of Sub thread
#Is_AliveThreads.py
import threading
def welcome(sname):
	print("\t\tHi {}, welcome() executed By:{}".format(sname,threading.current_thread().name))

#Main Program
print("----------------------------------------------------------------------------------------------")
print("Program Execution Started with:",threading.current_thread().name)
print("----------------------------------------------------------------------------------------------")
t1=threading.Thread(target=welcome,args=("RS",))
t1.name="Rossum"
print("Sub Thread Name={}  Execution Status before start()={}".format(t1.name,t1.is_alive()))
#dispatch the sub thread
t1.start()
print("Sub Thread Name={}  Execution Status after start()={}".format(t1.name,t1.is_alive()))
print("----------------------------------------------------------------------------------------------")
print("Program Execution Ended with:",threading.current_thread().name)
print("----------------------------------------------------------------------------------------------")


