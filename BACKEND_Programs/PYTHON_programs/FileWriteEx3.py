#Program saving Iterable Object Data By using writelines()
#FileWriteEx3.py
x={1:"PYTHON",2:"C",3:"C++",4:"Java",5:"Python"}
with open("stud1.data","a") as fp:
    fp.writelines(str(x)+"\n")
    print("Data Saved in File Successfully")
