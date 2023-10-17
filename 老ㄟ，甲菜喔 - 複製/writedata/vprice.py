import json
import urllib.request as url
import pandas as pd
import csv

webpage = url.urlopen("https://data.coa.gov.tw/Service/OpenData/FromM/FarmTransData.aspx?$top=100000&$skip=0&TcType=N04&UnitId=037")
webpage1 = url.urlopen("https://data.coa.gov.tw/Service/OpenData/FromM/FarmTransData.aspx?$top=100000&$skip=0&TcType=N05&UnitId=037")
data = json.load(webpage)
data1 = json.load(webpage1)

def WriteJSON(data, data1):
    with open('./writedata/price.json', 'w', newline='', encoding='utf-8') as newlist:
        json.dump((data, data1), newlist, indent=4, ensure_ascii=False, sort_keys=True)

data2 = WriteJSON(data, data1)


# def Json_to_csv(data, data1):
#     with open('./writedata/price.json', 'r', encoding='utf-8') as dataload:
#         loaded_data = json.load(dataload)
#     merged_data = loaded_data[0] + data + loaded_data[1] + data1
#     unique_data = [dict(t) for t in {tuple(d.items()) for d in merged_data}]

#     with open('./writedata/price.csv', 'w', encoding='utf-8', newline='') as data_file:
#         headers = unique_data[0].keys()
#         csv_writer = csv.DictWriter(data_file, fieldnames=headers)
#         csv_writer.writeheader()
#         csv_writer.writerows(unique_data)

# csvData = Json_to_csv(data, data1)

def Json_to_csv(data, data1):
    with open('./writedata/price.json', 'r', encoding='utf-8') as dataload:
        loaded_data = json.load(dataload)
    merged_data = loaded_data[0] + data + loaded_data[1] + data1
    unique_data = [dict(t) for t in {tuple(d.items()) for d in merged_data}]

    existing_data = pd.read_csv('./writedata/price.csv', encoding='utf-8')
    new_data = pd.DataFrame(unique_data)

    merged_data = pd.concat([existing_data, new_data], ignore_index=True)
    merged_data.to_csv('./writedata/price.csv', index=False, encoding='utf-8')

csvData = Json_to_csv(data, data1)

data3 = pd.read_csv('./writedata/price.csv')