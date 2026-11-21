#DictCompEx1.py
lst=[10,21,23,45,44,27,89,22]
el={val:val**2  for val in lst  if val%2==0}  # Det Comprehension
print(el,type(el))
print("---------------------------")
for k,v in el.items():
    print("{}--->{}".format(k,v))
print("---------------------------")