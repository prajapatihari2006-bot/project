import csv
filename ="D:/python/bca_20225_studlist.csv"
fields = []
rows = []
lcnt=1
with open(filename,'r') as csvfile:
    csvreader = csv.reader(csvfile)
    fields = next(csvreader)
    print(fields[0],"\t",fields[1],"\t",fields[2],"\t",fields[3])

    for row in csvreader:
        if len(row)>0:
            print(row[0],"\t",row[1],"\t",row[2],"\t",row[3])
            lcnt+=1

        print("total no.of rows:",lcnt)
