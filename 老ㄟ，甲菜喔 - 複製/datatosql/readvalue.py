import pymysql as sql
import csv
import pandas as pd

file='./writedata/value.csv'
class Value():
    def ReadValue(file):
        data=pd.read_csv(file)
        
        conn=sql.connect(host='localhost',port=3306,user='root',passwd='',database='vegsystem',charset='utf8')
        cursor=conn.cursor()

        query="insert into vdata(dName,iNumber,cName,coName,heat) values(%s,%s,%s,%s,%s)"

        for r in range(2,len(data)):
            dName=data.iloc[r,2]
            iNumber=data.iloc[r,0]
            cName=data.iloc[r,1]
            coName=data.iloc[r,4]
            heat=data.iloc[r,7]
            values=(str(dName),str(iNumber),str(cName),str(coName),str(heat))
            cursor.execute(query,values)

        cursor.close()
        conn.commit()
        conn.close()
    ReadValue(file)





















