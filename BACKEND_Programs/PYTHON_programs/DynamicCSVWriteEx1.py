#Program for Creating CSV File Dynamically
#By accepting Col Names with Records--List in List
#DynamicCSVWriteEx1.py
import csv
noc=int(input("Enter How Many Columns u Have:")) # 3
if(noc<=0):
    print("\t{} Invalid Number of Columns".format(noc))
else:
    colnames=[] # Create an empty list
    for i in range(1,noc+1):
        colname=input("Enter {} Col Name:".format(i))
        colnames.append(colname)
    else:
        #accept the records
        nor=int(input("Enter How Many Records u Have:"))
        if(nor<=0):
            print("\t{} is Invalid Number of Records".format(nor))
        else:
            records=list() # Outer List
            for i in range(1,nor+1):
                print("Enter {} Record Details".format(i))
                print('-------------------------------------')
                record=[] # Inner List
                for ci in range(len(colnames)):
                    colval=input("Enter Value for {}:".format(colnames[ci]))
                    record.append(colval)
                else:
                    print('-------------------------------------')
                    records.append(record)
            else:
                #accept the CSV File Name
                while(True):
                    csvfilename=input("Enter CSV File Name with an extension .csv:")
                    if(not csvfilename.endswith(".csv")):
                        print("\tInvalid CSV File Name-try again")
                    else:
                        break
                #Create CSV File with Col names and Records
                with open("E:\\KVR-PYTHON-4PM\\CSV\\"+csvfilename,"w") as fp:
                    csvwr=csv.writer(fp)
                    csvwr.writerow(colnames)
                    csvwr.writerows(records)
                    print("CSV File Created Dynamically--verify")