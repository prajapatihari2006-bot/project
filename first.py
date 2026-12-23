import sqlite3
import csv
filename-"D:\sqlite/stud_2025.csv"
fildes=["roll_no","name","city","age"]
def disp_stud(conn,query):
 cursor=conn.cursor()
 data=cursor.execute(qyery)
 with open(filename,'w',newline='' )as csvfile:

    csvwriter = csv.writer(csvfile)
    csvwriter.writerow(fields)
    for row in data:
        print(row[0],'\t',row[1],"\t",row[2],"\t",row[3])
        scvwriter.writerow(row)
conn = sqlite3.connect('D:\sqlite/stud_2025.csv')
query="select*from student where name like 'c%'"
disp_stud(conn,query)
seclect 
