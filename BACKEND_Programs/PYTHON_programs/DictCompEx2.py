#DictCompEx2.py
words=["apple","banana","mango","kiwi","python","sberry"]
d={word:len(word) for word in words}
print("--------------------------------------")
for k,v in d.items():
    print("\t{}-->{}".format(k,v))
print("--------------------------------------")