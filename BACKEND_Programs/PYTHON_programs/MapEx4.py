#Program for accepting List of words and Convert them into Upper Case
#MapEx4.py
print("Enter List of words Separated Comma")
words=[word for word in input().split(",")]
ucwords=list(map(lambda word:word.upper(),words))
print("----------------------------------------------")
print("\tOld Word\t\tNew Word")
print("----------------------------------------------")
for old,new in zip(words,ucwords):
    print("\t{}\t\t\t\t{}".format(old,new))
print("----------------------------------------------")
print("---------------------------OR--------------------")
ucwords=list(map(str.upper,words))
print("\tOld Word\t\tNew Word")
print("----------------------------------------------")
for old,new in zip(words,ucwords):
    print("\t{}\t\t\t\t{}".format(old,new))
print("----------------------------------------------")