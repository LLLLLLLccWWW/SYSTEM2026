import csv
import pandas as pd


file=open('./writedata/食品營養成分資料庫2022版(UPDATE1).csv',encoding='utf-8')
reader=csv.reader(file)
rows=[]
for row in reader:
    rows.append(row)
result=pd.DataFrame(rows)
file.close()

def WriteCSV(reader):
    with open('./writedata/value.csv','w',encoding='utf-8')as csvfile:
        writer=csv.writer(csvfile)
        s=reader.columns
        writer.writerow(s)
        for i in reader.index:
            s=[]
            for j in reader:
                s.append(reader[j].iloc[i])
            writer.writerow(s)
csvData=WriteCSV(result)

def ReadCSV(csvData):
    with open('./writedata/value.csv','r',encoding='utf-8') as cData:
        csv.reader(cData)
ReadCSV(csvData)


    


