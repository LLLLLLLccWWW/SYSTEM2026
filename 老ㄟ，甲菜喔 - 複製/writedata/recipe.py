import cfscrape
import bs4,csv,json

header={

    "Connection": "keep-alive",
    "Cookie": "MUID=0C5DF4B441ED6B481090E4EF45ED6D18",
    "Origin": "https://icook.tw",
    "Pragma": "no-cache",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "cross-site",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36",
}
scraper=cfscrape.create_scraper()
web=scraper.get(('https://icook.tw/'),headers=header)
soup=bs4.BeautifulSoup(web.text,'html.parser')

names1=[]
names2=[]
names3=[]
names4=[]
names5=[]
names6=[]
names7=[]
names8=[]
names9=[]
names10=[]

names11=[]
names12=[]
names13=[]
names14=[]
names15=[]
names16=[]
names17=[]
names18=[]
names19=[]
names20=[]

names21=[]
names22=[]
names23=[]

foods1=[]
foods2=[]
foods3=[]
foods4=[]
foods5=[]
foods6=[]
foods7=[]
foods8=[]
foods9=[]
foods10=[]

foods11=[]
foods12=[]
foods13=[]
foods14=[]
foods15=[]
foods16=[]
foods17=[]
foods18=[]
foods19=[]
foods20=[]

foods21=[]
foods22=[]
foods23=[]

times1=[]
times2=[]
times3=[]
times4=[]
times5=[]
times6=[]
times7=[]
times8=[]
times9=[]
times10=[]

times11=[]
times12=[]
times13=[]
times14=[]
times15=[]
times16=[]
times17=[]
times18=[]
times19=[]
times20=[]

times21=[]
times22=[]
times23 =[]

quentitys1=[]
step1=[]
allstep1=[]
recipe={
        'recipe':[]
}

classes=soup.find_all('a',"dropdown-categories-item-link")
for item in classes:
    recipe_url='https://icook.tw/'+item['href']
    recipe_res=scraper.get((recipe_url),headers=header)
    recipe_soup=bs4.BeautifulSoup(recipe_res.content,'html.parser')
    if item['href']=="/categories/208":
        for page in range(1,54):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')
            r_url=recipe1_soup.find_all('a',"browse-recipe-link")

            for item in name:
                names1.append(item.text.strip())
            for item in food:
                foods1.append(item.text.strip())
            # for item in quentity:
            #     quentity_url=recipe_url+item['href']
            #     quentity_res=scraper.get((quentity_url),headers=header)
            #     quentity_soup=bs4.BeautifulSoup(quentity_res.content,'html.parser')
            #     if item['href']:
            #         q=quentity_soup.find_all('li',attrs={"class":"ingredient"})
            #         for item1 in q:
            #             foods1.append(item.find('a').text.strip())
            #             quentitys1.append(item.find('div').text.strip())
            #     else:
            #         print('nothing')
            
            # for item in r_url:
            #     step_url=recipe_url+item['href']
            #     step_res=scraper.get((step_url),headers=header)
            #     step_soup=bs4.BeautifulSoup(step_res.content,'html.parser')
            #     if item['href']:
            #         s=step_soup.find_all('ul',"recipe-details-steps")
            #         for item1 in s:
            #             step1.append(item1.find('p').text.strip())
            #     else:
            #         print('nothing')
            for item in time:
                times1.append(item.find('li').text.strip())

        for i in range(len(names1)):
            recipe['recipe'].append({
                'name':names1[i],
                'type':'熱炒',
                'food':foods1[i],
                # 'quentity':quentitys1[i],
                # 'step':step1[i],
                'time or like':times1[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/10":
        for page in range(1,50):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names2.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods2.append(item.text.strip())
            for item in time:
                times2.append(item.find('li').text.strip())

        for i in range(len(names2)):
            recipe['recipe'].append({
                'name':names2[i],
                'type':'涼拌',
                'food':foods2[i],
                'time or like':times2[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)
    
    elif item['href']=="/categories/104":
        for page in range(1,13):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names3.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods3.append(item.text.strip())
            for item in time:
                times3.append(item.find('li').text.strip())

        for i in range(len(names3)):
            recipe['recipe'].append({
                'name':names3[i],
                'type':'烤肉',
                'food':foods3[i],
                'time or like':times3[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/207":
        for page in range(1,17):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names4.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods4.append(item.text.strip())
            for item in time:
                times4.append(item.find('li').text.strip())

        for i in range(len(names4)):
            recipe['recipe'].append({
                'name':names4[i],
                'type':'滷味',
                'food':foods4[i],
                'time or like':times4[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/491":
        for page in range(1,43):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names5.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods5.append(item.text.strip())
            for item in time:
                times5.append(item.find('li').text.strip())

        for i in range(len(names5)):
            recipe['recipe'].append({
                'name':names5[i],
                'type':'炸物',
                'food':foods5[i],
                'time or like':times5[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/8":
        for page in range(1,100):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names6.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods6.append(item.text.strip())
            for item in time:
                times6.append(item.find('li').text.strip())

        for i in range(len(names6)):
            recipe['recipe'].append({
                'name':names6[i],
                'type':'湯',
                'food':foods6[i],
                'time or like':times6[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/241":
        for page in range(1,5):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names7.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods7.append(item.text.strip())
            for item in time:
                times7.append(item.find('li').text.strip())

        for i in range(len(names7)):
            recipe['recipe'].append({
                'name':names7[i],
                'type':'鍋物',
                'food':foods7[i],
                'time or like':times7[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    # elif item['href']=="/categories/46":
    #     for page in range(1,101):
    #         web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
    #         recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
    #         name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
    #         # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
    #         food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
    #         time=recipe1_soup.find_all('div','browse-recipe-content')

    #         for item in name:
    #             names1.append(item.text.strip())
    #         # for item in desc:
    #         #     descs1.append(item.text.strip())
    #         for item in food:
    #             foods1.append(item.text.strip())
    #         for item in time:
    #             times1.append(item.find('li').text.strip())

    #     for i in range(len(names1)):
    #         recipe['recipe'].append({
    #             'name':names1[i],
    #             'type':'米食',
    #             'food':foods1[i],
    #             'time or like':times1[i]

    #         })
    #     with open("recipe1.json",'w',encoding='utf-8') as file:
    #         json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    # elif item['href']=="/categories/360":
    #     for page in range(1,101):
    #         web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
    #         recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
    #         name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
    #         # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
    #         food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
    #         time=recipe1_soup.find_all('div','browse-recipe-content')

    #         for item in name:
    #             names1.append(item.text.strip())
    #         # for item in desc:
    #         #     descs1.append(item.text.strip())
    #         for item in food:
    #             foods1.append(item.text.strip())
    #         for item in time:
    #             times1.append(item.text.strip())

    #     for i in range(len(foods1)):
    #         recipe['recipe'].append({
    #             'name':names1[i],
    #             'type':'麵食',
    #             'food':foods1[i],
    #             'time or like':times1[i]

    #         })
    #     with open("recipe1.json",'w',encoding='utf-8') as file:
    #         json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/368":
        for page in range(1,20):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names8.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods8.append(item.text.strip())
            for item in time:
                times8.append(item.find('li').text.strip())

        for i in range(len(names8)):
            recipe['recipe'].append({
                'name':names8[i],
                'type':'米粉',
                'food':foods8[i],
                'time or like':times8[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/14":
        for page in range(1,58):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names9.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods9.append(item.text.strip())
            for item in time:
                times9.append(item.find('li').text.strip())

        for i in range(len(names9)):
            recipe['recipe'].append({
                'name':names9[i],
                'type':'粥',
                'food':foods9[i],
                'time or like':times9[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/47":
        for page in range(1,31):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names10.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods10.append(item.text.strip())
            for item in time:
                times10.append(item.find('li').text.strip())

        for i in range(len(names10)):
            recipe['recipe'].append({
                'name':names10[i],
                'type':'餃子鍋貼',
                'food':foods10[i],
                'time or like':times10[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/411":
        for page in range(1,40):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names11.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods11.append(item.text.strip())
            for item in time:
                times11.append(item.find('li').text.strip())

        for i in range(len(foods11)):
            recipe['recipe'].append({
                'name':names11[i],
                'type':'軟體海鮮',
                'food':foods11[i],
                'time or like':times11[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/44":
        for page in range(1,101):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names12.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods12.append(item.text.strip())
            for item in time:
                times12.append(item.find('li').text.strip())

        for i in range(len(names12)):
            recipe['recipe'].append({
                'name':names12[i],
                'type':'魚類',
                'food':foods12[i],
                'time or like':times12[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    # elif item['href']=="/categories/39":
    #     for page in range(1,101):
    #         web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
    #         recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
    #         name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
    #         # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
    #         food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
    #         time=recipe1_soup.find_all('div','browse-recipe-content')

    #         for item in name:
    #             names1.append(item.text.strip())
    #         # for item in desc:
    #         #     descs1.append(item.text.strip())
    #         for item in food:
    #             foods1.append(item.text.strip())
    #         for item in time:
    #             times1.append(item.find('li').text.strip())

    #     for i in range(len(names2)):
    #         recipe['recipe'].append({
    #             'name':names1[i],
    #             'type':'牛肉',
    #             'food':foods1[i],
    #             'time or like':times1[i]

    #         })
    #     with open("recipe1.json",'w',encoding='utf-8') as file:
    #         json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/40":
        for page in range(1,100):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names13.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods13.append(item.text.strip())
            for item in time:
                times13.append(item.find('li').text.strip())

        for i in range(len(names13)):
            recipe['recipe'].append({
                'name':names13[i],
                'type':'豬肉',
                'food':foods13[i],
                'time or like':times13[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/38":
        for page in range(1,101):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names14.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods14.append(item.text.strip())
            for item in time:
                times14.append(item.find('li').text.strip())

        for i in range(len(names14)):
            recipe['recipe'].append({
                'name':names14[i],
                'type':'雞肉',
                'food':foods14[i],
                'time or like':times14[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

    elif item['href']=="/categories/301":
        for page in range(1,101):
            web1=scraper.get((recipe_url+f'?page={page}'),headers=header)
            recipe1_soup=bs4.BeautifulSoup(web1.content,'html.parser')
            name=recipe1_soup.find_all('h2',attrs={"class":"browse-recipe-name"})
            # desc=recipe1_soup.find_all('blockquote',attrs={'class':'browse-recipe-content-description'})
            food=recipe1_soup.find_all('p',attrs={'class':'browse-recipe-content-ingredient'})
            time=recipe1_soup.find_all('div','browse-recipe-content')

            for item in name:
                names15.append(item.text.strip())
            # for item in desc:
            #     descs1.append(item.text.strip())
            for item in food:
                foods15.append(item.text.strip())
            for item in time:
                times15.append(item.find('li').text.strip())

        for i in range(len(names15)):
            recipe['recipe'].append({
                'name':names15[i],
                'type':'蛋',
                'food':foods15[i],
                'time or like':times15[i]

            })
        with open("./writedata/recipe.json",'w',encoding='utf-8') as file:
            json.dump(recipe,file,ensure_ascii=False,indent=4,sort_keys=True)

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
