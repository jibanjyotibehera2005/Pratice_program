#Program for Getting those words and their lngth
#whose First and Last Letters are Same But they should not palindrome
#DictCompEx2.py
words=["apple","window","level","civic","test","madam"]
d={word:len(word) for word in words if word[0]==word[-1] and word!=word[::-1]}
print(d)
print("--------------------------------------")
for k,v in d.items():
    print("\t{}-->{}".format(k,v))
print("--------------------------------------")
