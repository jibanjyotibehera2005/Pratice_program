#Program for Demonstrating sub()
#SubEx1.py
import re
gd="python is an oop lang"
gd1=re.sub(r"\s","->",gd)
print("Given Data=",gd)
print("Substituted Data=",gd1)
gd2=re.sub("->","#",gd1)
print("Substituted Data=",gd2)
print("------------------------------------------------")
s="MISSISSIPPI"
print("Given Data=",s)
s1=re.sub("I","J",s)
print("Substituted Data=",s1)
s2=s1.replace("J","K")
print("Replaced Data=",s2)

