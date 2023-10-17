import pymysql as sql
import csv

file = './writedata/price.csv'

def ReadPrice(file):
    conn = sql.connect(host='localhost', port=3306, user='root', passwd='', database='vegsystem', charset='utf8')
    cursor = conn.cursor()

    query = "INSERT IGNORE INTO vprice(dName, tDate, mName, iPrice, mPrice, lPrice, aPrice, tVolume) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"

    with open(file, 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header row

        for row in reader:
            dName = row[3]
            tDate = row[0]
            mName = row[5]
            iPrice = row[6]
            mPrice = row[7]
            lPrice = row[8]
            aPrice = row[9]
            tVolume = row[10]
            values = (dName, tDate, mName, iPrice, mPrice, lPrice, aPrice, tVolume)
            cursor.execute(query, values)

    cursor.close()
    conn.commit()
    conn.close()

ReadPrice(file)




















