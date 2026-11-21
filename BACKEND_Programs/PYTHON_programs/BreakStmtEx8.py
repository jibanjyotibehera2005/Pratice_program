#program for accepting any word and Decide
#Whether It is Vowel OR Not
#BreakStmtEx8.py
word=input("Enter any word: ")  # Mango
res="NOT VOWEL WORD"
for ch in word:
    if ch.lower() in "aeiou":
        res="VOWEL WORD"
        break
print("\t{} is {}".format(word,res))
