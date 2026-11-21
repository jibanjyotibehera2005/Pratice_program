#Program for Finding Default Thread Name
#DefaultThreadEx.py
import threading
tname=threading.current_thread().name
print("Default Thread Name=",tname)
print("Default Number of Threads=",threading.active_count())

