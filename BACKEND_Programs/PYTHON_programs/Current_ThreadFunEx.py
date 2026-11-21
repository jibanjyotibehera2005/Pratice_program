#Program for Obtaining The Thread Name which is Executing the Logic of Function
#Current_ThreadFunEx.py
import threading
t=threading.current_thread()
print("Default Thread=",t.name) # MainThread
print("------------------------OR------------------------")
print("Default Thread=",threading.current_thread().name)