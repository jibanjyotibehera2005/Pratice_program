#Program for accepting a Line of Text
# display all words and their chars in words
#InnerLoopsEx6.py
line=input("Enter a Line of Text:")
words=line.split()
print("Given Line=",line)
for word in words:#Outer Loop--supply the word
    print("---------------------------------")
    print("{}".format(word))
    for ch in word:#Inner loop-display chars in word
        print("\t{}".format(ch))
    else:
        print("---------------------------------")