#program for accepting a Line of Text and Count Number of Words and lso
#display Words
#NumberOFWordsCount.py
line=input("Enter a Line of Text:")
words=line.split()
for word in words:
    print("\t{}".format(word))
print("Number of Words=",len(words))
print("--------------OR------------------------")
words=line.split()
length=0
for word in words:
    print("\t{}".format(word))
    length=length+1
else:
    print("Number of Words=",length)