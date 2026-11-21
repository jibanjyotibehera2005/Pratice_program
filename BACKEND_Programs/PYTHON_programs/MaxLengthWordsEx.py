#program for Finding Max Length Word from List of Words
#MaxLengthWordsEx.py
now=int(input("Enter How Many Words have:"))
if(now<=0):
    print("\t{} is Invalid Input".format(now))
else:
    words=[]
    for i in range(1,now+1):
        word=input("Enter {} Word:".format(i))
        words.append(word)
    else:
        print("List of Words=",words)#Python,Django,HTML,Java,Hyderabad,C++]
        #Code for Finding Max length word
        d={} # empty dict
        for word in words:
            d[word]=len(word)
        else:
            print("---------------------------------------")
            print("List of Max Lengh Word")
            print("---------------------------------------")
            maxlength=max(d.values())#maxlength=8
            for w,wl in d.items():
                if(wl==maxlength):
                    print("\t{}".format(w))
            print("---------------------------------------")