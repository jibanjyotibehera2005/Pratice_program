#program for accepting word
#From Key Board and Decide whether It Vowel Or Not
#TernaryOpEx5.py
word=input("Enter Any Word:") #Mango / KVR
res="Vowel" if "a" in word or 'e' in word or "i" in word or "o" in word or "u" in word or \
    "A" in word or "E" in word or "I" in word or "O" in word or "U" in word else "Not Vowel"
print("\t{} is {}".format(word,res))
