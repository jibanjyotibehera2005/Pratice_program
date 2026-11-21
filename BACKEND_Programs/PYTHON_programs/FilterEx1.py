#Program for Filtering all Even Numbers
#FilterEx1.py
def even(val):
    if(val%2==0):
        return True
    else:
        return False

#Main Program
lst=[10,21,22,31,33,32,34,56,55,78,77]
filtobj=filter(even,lst)  # Fcatory Function--here filtobj is an object of <class, filter>
# Convert Filter Object into List / set / tuple
ps=list(filtobj)
print("List of Even Numbers=",ps)



