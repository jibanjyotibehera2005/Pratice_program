#program for accepting word
#From Key Board and Decide whether It Vowel Or Not
#TernaryOpEx6.py
word=input("Enter Any Word:") #Mango / KVR
res="Not Vowel" if set(word).isdisjoint(set("aeiouAEIOU")) else "Vowel"
print("\t{} is {}".format(word,res))
