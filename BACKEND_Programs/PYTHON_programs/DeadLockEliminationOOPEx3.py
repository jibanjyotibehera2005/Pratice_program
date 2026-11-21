#DeadLockEliminationOOPEx3.py
import threading,time
class VM:
	K=threading.Lock()  #Step-1
	def givemoney(self,amt):
		VM.K.acquire() #Step-2
		global VMAccBal
		if(amt>VMAccBal):
			print("Hi Customer:{} , {} Amout Cheque Bounced-Contact at Source".format(threading.current_thread().name,amt))
			time.sleep(2)
		else:
				VMAccBal=VMAccBal-amt
				print("Hi Customer:{} , {} Amout Cheque Cleared".format(threading.current_thread().name,amt))
				time.sleep(2)
				print("\tNow Account Bal in VM:",VMAccBal)
				time.sleep(2)
		VM.K.release() #Step-3


#Main Program
VMAccBal=4000  # Here VMAccBal is Global Var
#Create FOUR Sub Threads
t1=threading.Thread(target=VM().givemoney,args=(3500,) )
t1.name="Bindu"
t2=threading.Thread(target=VM().givemoney,args=(2500,) )
t2.name="Bhavana"
t3=threading.Thread(target=VM().givemoney,args=(1500,) )
t3.name="Bhayava"
t4=threading.Thread(target=VM().givemoney,args=(2800,) )
t4.name="Nandhini"
t5=threading.Thread(target=VM().givemoney,args=(500,) )
t5.name="KVR"
#Dispatch the sub threads
t1.start()
t2.start()
t3.start()
t4.start()
t5.start()


