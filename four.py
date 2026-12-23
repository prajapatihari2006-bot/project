import csv
fields = ['eno','name','salary','city']
path = "D:/python/csv_samples"
file=input("enter filename")
filepath=path+file
csvfile=open(filepath,'w')
csvwriter = csv.writer(csvfile)
csvwriter.writerow(fields)
n=int(input("how many data"))

for x in range(1,n+1):
    eno=input("enter eno")
    name=input("enter name")
    salary=input("enter salary")
    city=input("enter city")
    rows=[eno,name,salay,city]
    csvwriter.writerow(rows)
    csvfile.close()
