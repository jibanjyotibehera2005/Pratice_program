#Program for Reading List of Words Separated by Comma
#ListCompEx4.py
print("Enter Lst of Values Separated by Comma")
words=[word for word in input().split(",")]
print(words)
print("---------------------------------------------------")
#Get Those words whose length ranges between 3 and 4
print("Enter Lst of Values Separated by Comma")
words34=[word for word in input().split(",")  if len(word) in range(3,5)]
print(words34)
