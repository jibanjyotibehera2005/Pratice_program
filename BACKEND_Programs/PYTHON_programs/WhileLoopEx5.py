#program for accepting a Line of Text / Word and display all Chars
#WhileLoopEx5.py
s=input("Enter Any Word / Line of Text:")
print("By using while loop  in Forward Direction with +VE Indices")
i=0
while(i<len(s)):
    print('\t{}'.format(s[i]))
    i=i+1
print("-----------------------------------------")
print("By using while loop  in Forward Direction with -VE Indices")
i=-len(s)
while(i<=-1):
    print("\t{}".format(s[i]))
    i=i+1
print("-----------------------------------------")
print("By using while loop  in Backward Direction with +VE Indices")
i=len(s)-1
while(i>=0):
    print("\t{}".format(s[i]))
    i=i-1
print("-----------------------------------------")
print("By using while loop  in Backward Direction with -VE Indices")
i=-1
while(i>=-len(s)):
    print("\t{}".format(s[i]))
    i=i-1
print("-----------------------------------------")