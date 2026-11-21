#Program for Reading List of Values and find their Squares
#DictCompEx4.py
print("Enter List of Numerical Values Separated By Space:")
numssq={float(val):float(val)**2  for val in input().split()}
print("------------------------------------")
print("\tNums\t\tSquares")
print("------------------------------------")
for num,sqv in numssq.items():
    print("\t{}\t\t{}".format(num,sqv))
print("------------------------------------")