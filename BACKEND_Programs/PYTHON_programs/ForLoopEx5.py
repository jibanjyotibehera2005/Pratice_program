#program for accepting a Line of Text / Word and display all Chars
#WhileLoopEx5.py
s=input("Enter a Word / Line of Text:")
print("By using for loop  in Forward Direction without Indices")
for ch in s:
    print("\t{}".format(ch))
print("----------------------------------------")
print("By using for loop  in Backward Direction without Indices")
for ch in s[::-1]:
    print("\t{}".format(ch))
print("----------------------------------------")
print("By using for loop  in Forward Direction with +VE Indices")
for i in range(0,len(s)):
    print("\t{}".format(s[i]))
print("----------------------------------------")
print("By using for loop  in Forward Direction with -VE Indices")
for i in range(-len(s),0):
    print("\t{}".format(s[i]))
print("----------------------------------------")
print("By using for loop  in Backward Direction with +VE Indices")
for i in range(len(s)-1,-1,-1):
    print("\t{}".format(s[i]))
print("----------------------------------------")
print("By using for loop  in Backward Direction with -VE Indices")
for i in range(-1,-len(s)-1,-1):
    print("\t{}".format(s[i]))
print("----------------------------------------")