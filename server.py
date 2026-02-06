#flaskの取り入れ
from flask import Flask
from flask import request
from flask import render_template
import datetime
import pandas as pd

#アプリケーションサーバーの定義
app=Flask(__name__)

#ルーティングの設定
@app.route('/')
def index():
    dt_now=datetime.datetime.now()
    return render_template('/htmls/login.html',
                           time=dt_now.strftime('%Y年%m月%d日　%H：%M：%S'))
#パスワード忘れ対応
@app.route('/password')
def password():
    login1=request.args.get('login')
    dt_now = datetime.datetime.now()
    return render_template('htmls/password.html',login=login1,time=dt_now.strftime('%Y年%m月%d日 %H:%M:%S'))
#    if login=='1':
#        return render_template('/htmls.password.html')
#    else:
#        return 'ホームページからアクセスしてください。'

@app.route('/login',methods=['POST'])
def login():
    name=str(request.form['username'])
    pwd=str(request.form['pwd'])
    print(name,'is trying to login. pwd is',pwd)
    df=pd.read_excel('data.xlsx',sheet_name='user_info')
    if len(df[df['username']==name])==0:
        return '{0}のユーザが存在しません。'.format(name)
    else:
        re_df=pd.read_excel('data.xlsx',sheet_name='reports')
        dt_now=datetime.datetime.now()
        return render_template('/htmls/home.html', reports=re_df
                           ,username=name
                           ,time=dt_now.strftime('%Y年%m月%d日 %H:%M:%S'))

if __name__=='__main__':
    app.run()