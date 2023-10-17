import pymysql as sql
import csv
import pandas as pd

file='./writedata/recipe.csv'
class Price():
    def ReadPrice(file):
        data=pd.read_csv(file)

        conn=sql.connect(host='localhost',port=3306,user='root',passwd='',database='vegsystem',charset='utf8')
        cursor=conn.cursor()

        query="insert into recipe(dId,rName,type,pQuantity,ingredients,cTime,step) values(%s,%s,%s,%s,%s,%s,%s)"

        for r in range(0,len(data)):
            ingredients=data.iloc[r,0]
            rName=data.iloc[r,1]
            cTime=data.iloc[r,2]
            type=data.iloc[r,3]
            pQuantity=3
            step=0
            values=(r+1,str(rName),str(type),str(pQuantity),str(ingredients),str(cTime),str(step))
            cursor.execute(query,values)

        cursor.close()
        conn.commit()
        conn.close()

    ReadPrice(file)




















