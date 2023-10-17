import csv,json

with open('./writedata/recipe.json','r',encoding='utf-8') as dataload:
    data=json.load(dataload)
data_file=open('./writedata/recipe.csv','w',encoding='utf-8')

csv_writer=csv.writer(data_file)
count=0
for pdata in data['recipe']:
    if count==0:
        headers=pdata.keys()
        csv_writer.writerow(headers)
        count+=1
    csv_writer.writerow(pdata.values())
data_file.close()
