#Program for Obtaining The Thread Name and
#Number of Threads which is/are Executing the Logic of Functions
#Active_CountFunEx.py
import threading
t=threading.current_thread()
print("Default Thread=",threading.current_thread().name) # MainThread
act=threading.active_count()
print("Number of Active Threads=",act) # 1