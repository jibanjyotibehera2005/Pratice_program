#ListCompEx2.py
lst=[10,-21,23,-34,56,-78,0,12,-34]
el=[val for val in lst if val>0] # list Comp for +VE Vals
nl=[val for val in lst if val<0] # list Comp for -VE Vals
print("List of Vals=",lst)
print("List of +VE Vals=",el)
print("List of -VE Vals=",nl)