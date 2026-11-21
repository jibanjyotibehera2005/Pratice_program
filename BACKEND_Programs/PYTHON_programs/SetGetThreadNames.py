#Program for Getting the Sub Thread Name and Setting the Sub Thread Name
#SetGetThreadNames.py
import threading
def welcome(sname):
	print("\tHi {}, welcome() executed By:{}".format(sname,threading.current_thread().name))

#Main Program
t1=threading.Thread(target=welcome,args=("RS", ) )
#print("Default Name of Sub Therad=",t1.getName())--->getName()-->Not Recommended to Use bcoz It is Deprecated
print("Default Name of Sub Therad before Setting=",t1.name)
#set the programmer-defined name to sub thread
#t1.setName("Rossum")------>setName()-->Not Recommended to Use bcoz It is Deprecated
t1.name="Rossum" 
print("Default Name of Sub Therad after setting=",t1.name)
#dispatch sub thread
t1.start()


