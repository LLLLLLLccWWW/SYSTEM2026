from flask import Flask,session,url_for,request,render_template,redirect,jsonify
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session,sessionmaker
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text


app = Flask(__name__, template_folder="templates",static_folder='static')

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
DB_URI="mysql+pymysql://root:@127.0.0.1:3306/vegsystem"
app.config['SQLALCHEMY_DATABASE_URI'] = DB_URI
app.config['SQLALCHEMY_ECHO']=True

db=SQLAlchemy()
db.init_app(app)

# 首頁
@app.route('/')
def index():
    sql = text("SELECT * FROM `vprice`")
    results=db.session.execute(sql)
    link1=url_for('vdataindex')
    link2=url_for('recipeindex')
    return render_template('price.html',results=results,link1=link1,link2=link2)

#菜價查詢
@app.route('/price',methods=['GET','POST'])
def price():
    if request.method=='POST':
        keyword=request.form.get('nameSearch')
        date1=request.form.get('date1')
        date2=request.form.get('date2')
        city=request.form.get('city')
        link1=url_for('vdataindex')
        link2=url_for('recipeindex')

        results=[]

        if keyword:
            results=db.session.execute(
                text("SELECT * FROM `vprice` WHERE dName LIKE :keyword"),
                {'keyword':f"%{keyword}%"}
            ).fetchall()

        if date1 and date2:
            results=db.session.execute(
                text("SELECT * FROM `vprice` WHERE tDate BETWEEN :date1 AND :date2"),
                {'date1':date1,'date2':date2}
            ).fetchall()

        if city:
            results=db.session.execute(
                text("SELECT * FROM `vprice` WHERE mName LIKE :city"),
                {'city':f"%{city}%"}
            ).fetchall()
        
        if keyword and date1 and date2:
            results=db.session.execute(
                text("SELECT * FROM `vprice` WHERE dName LIKE :keyword AND tDate BETWEEN :date1 AND :date2"),
                {'keyword':f"%{keyword}%",'date1':date1,'date2':date2}
            ).fetchall()
        
        if keyword and city:
            results=db.session.execute(
                text("SELECT * FROM `vprice` WHERE dName LIKE :keyword AND mName LIKE :city"),
                {'keyword':f"%{keyword}%",'city':f"%{city}%"}
            ).fetchall()

        if date1 and date2 and city:
            results=db.session.execute(
                text("SELECT * FROM `vprice` WHERE tDate BETWEEN :date1 AND :date2 AND mName LIKE :city"),
                {'date1':date1,'date2':date2,'city':f"%{city}%"}
            ).fetchall()

        if keyword and date1 and date2 and city:
            results=db.session.execute(
                text("SELECT * FROM `vprice` WHERE dName LIKE :keyword AND tDate BETWEEN :date1 AND :date2 AND mName LIKE :city"),
                {'keyword':f"%{keyword}%",'date1':date1,'date2':date2,'city':f"%{city}%"}
            ).fetchall()

        return render_template('price.html',results=results,link1=link1,link2=link2)
    return redirect('/')

#蔬菜資料首頁
@app.route('/vdata')
def vdataindex():
    link1 = url_for('index')
    link2 = url_for('recipeindex')
    link3=url_for('vdata_Sub')
    sql = text("SELECT * FROM vdata")
    results = db.session.execute(sql)
    return render_template('data.html', results=results, link1=link1, link2=link2,link3=link3)

#蔬菜資料訂閱收藏夾
@app.route('/vdata/Sub')
def vdata_Sub():
    sql = text("SELECT * FROM vsubscription")
    results = db.session.execute(sql)
    link1=url_for('vdataindex')
    return render_template('datafolder.html', results=results,link1=link1)

#蔬菜資料搜尋
@app.route('/vdata/search', methods=['GET', 'POST'])
def vdata_search():
    if request.method == 'POST':
        types = request.form.get('vtype')
        keyword = request.form.get('nameSearch')
        sub = request.form.get('submit')
        subfolder=request.form.get('SubFolder')
        link1 = url_for('index')
        link2 = url_for('recipeindex')
        link3=url_for('vdata_Sub')
        subscription_message = None
        results = []

        if types:
            results = db.session.execute(
                text("SELECT * FROM vdata WHERE cName = :types"),
                {'types': types}
            ).fetchall()

        if keyword:
            results = db.session.execute(
                text("SELECT * FROM vdata WHERE dName LIKE :keyword OR coName LIKE :keyword"),
                {'keyword': f'%{keyword}%'}
            ).fetchall()

        if types and keyword:
            results = db.session.execute(
                text("SELECT * FROM vdata WHERE cName = :types AND (dName LIKE :keyword OR coName LIKE :keyword)"),
                {'types': types, 'keyword': f'%{keyword}%'}
            ).fetchall()

        if sub:
            dId = request.form.get('dId')
            dName = request.form.get('dName')
            iNumber = request.form.get('iNumber')
            cName = request.form.get('cName')
            coName = request.form.get('coName')
            heat = request.form.get('heat')
            subscription_query = db.session.execute(
                text("SELECT * FROM vsubscription WHERE dId = :dId"),
                {'dId': dId}
            )
            is_subscribed = subscription_query.fetchone() is not None
            if is_subscribed:
                subscription_message = '已訂閱過，不可重複訂閱'
            else:
                sql = text("INSERT INTO vsubscription (dId, dName, iNumber, cName, coName, heat) VALUES (:dId, :dName, :iNumber, :cName, :coName, :heat)")
                params = {'dId': dId, 'dName': dName, 'iNumber': iNumber, 'cName': cName, 'coName': coName, 'heat': heat}
                db.session.execute(sql, params)
                db.session.commit()
                subscription_message = '訂閱成功'

        if subfolder:
            return url_for('vdata_Sub')

        # 若 results 為空，顯示全部蔬菜資料
        if not results:
            results = db.session.execute(text("SELECT * FROM vdata")).fetchall()

        return render_template('data.html', results=results, link1=link1, link2=link2,link3=link3, subscription_message=subscription_message)

    return redirect('/vdata')

#食譜首頁
@app.route('/recipe')
def recipeindex():
    link1=url_for('index')
    link2=url_for('vdataindex')
    link3=url_for('recipe_collect')
    link4=url_for('recipe_write')
    sql=text("SELECT * FROM recipe WHERE type='涼拌'")
    results=db.session.execute(sql)
    return render_template('recipe.html',link1=link1,link2=link2,link3=link3,link4=link4,results=results)

#食譜查詢
@app.route('/recipe/search',methods=['GET','POST'])
def recipe_search():
    if request.method=='POST':
        rkeyword=request.form.get('recipenameSearch')
        ikeyword=request.form.get('ingnameSearch')
        link1 = url_for('index')
        link2 = url_for('vdataindex')
        link3=url_for('recipe_collect')
        link4=url_for('recipe_write')
        collect=request.form.get('submit')
        collect_message = None
        results = []

        if rkeyword:
            results=db.session.execute(
                text("SELECT * FROM recipe WHERE rName LIKE :rName"),
                {'rName':f'%{rkeyword}%'}
            ).fetchall()

        if ikeyword:
            results=db.session.execute(
                text("SELECT * FROM recipe WHERE ingredients LIKE :ingredients"),
                {'ingredients':f'%{ikeyword}%'}
            ).fetchall()

        if rkeyword and ikeyword:
            results=db.session.execute(
                text("SELECT * FROM recipe WHERE rName LIKE :rName AND ingredients LIKE :ingredients"),
                {'rName':f'%{rkeyword}%','ingredients':f'%{ikeyword}%'}
            ).fetchall()

        if collect:
            dId = request.form.get('dId')
            rName = request.form.get('rName')
            types = request.form.get('type')
            pQuantity = request.form.get('pQuantity')
            ingredients = request.form.get('ingredients')
            cTime = request.form.get('cTime')
            collect_query=db.session.execute(
                text("SELECT * FROM rcollection WHERE dId = :dId"),
                {'dId':dId}
            )
            is_collected=collect_query.fetchone() is not None
            if is_collected:
                collect_message='已收藏過，不可重複收藏'
            else:
                sql=text("INSERT INTO rcollection(dId,rName,type,pQuantity,ingredients,cTime)VALUES(:dId,:rName,:type,:pQuantity,:ingredients,:cTime)")
                parems={'dId':dId,'rName':rName,'type':types,'pQuantity':pQuantity,'ingredients':ingredients,'cTime':cTime}
                db.session.execute(sql,parems)
                db.session.commit()
                collect_message='收藏成功'

        # 若 results 為空，顯示預設食譜
        if not results:
            results = db.session.execute(text("SELECT * FROM recipe WHERE type='涼拌'")).fetchall()

        return render_template('recipe.html',link1=link1,link2=link2,link3=link3,link4=link4,results=results,collect_message=collect_message)
    return redirect('/recipe')

#食譜收藏
@app.route('/recipe/collect')
def recipe_collect():
    sql=text("SELECT * FROM rcollection")
    link1=url_for('recipeindex')
    results=db.session.execute(sql)
    return render_template('recipe_collect.html',results=results,link1=link1)

# 寫食譜
@app.route('/recipe/write', methods=['GET', 'POST'])
def recipe_write():
    write_message = None
    link1=url_for('recipeindex')
    if request.method == 'POST':
        rName = request.form.get('rName')
        types = request.form.get('type')
        pQuantity = request.form.get('pQuantity')
        ingredients = request.form.get('ingredients')
        cTime = request.form.get('cTime')
        steps = request.form.get('steps')
        
        sql = text("INSERT INTO recipe(rName, type, pQuantity, ingredients, cTime, step) VALUES (:rName, :type, :pQuantity, :ingredients, :cTime, :steps)")
        params = {'rName': rName, 'type': types, 'pQuantity': pQuantity, 'ingredients': ingredients, 'cTime': cTime, 'steps': steps}
        db.session.execute(sql, params)
        db.session.commit()

        write_message = '撰寫成功'

    return render_template('writerecipe.html', write_message=write_message,link1=link1)
    
if __name__=='__main__':
    app.run(debug=True)