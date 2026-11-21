#Program for accepting List of words and Convert them into Upper Case
#MapEx5.py
def kvrupper(word):
    uc=""
    for ch in word:
        if ord(ch) in range(97,123):
            uc=uc+chr(ord(ch)-32)
        else:
            uc=uc+ch
    return uc
#Main Program
print("Enter List of words Separated Comma")
words=[word for word in input().split(",")]
ucwords=list(map(lambda word:kvrupper(word),words))
print("----------------------------------------------")
print("\tOld Word\t\tNew Word")
print("----------------------------------------------")
for old,new in zip(words,ucwords):
    print("\t{}\t\t\t\t{}".format(old,new))
print("----------------------------------------------")