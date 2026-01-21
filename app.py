import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# get the route for the database file
basedir = os.path.abspath(os.path.dirname(__file__))

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'tracker.db')

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)

class StudyRecord(db.Model):
    __tablename__ = 'study_record'

    id = db.Column(db.Integer, primary_key=True)  # 主键ID，自动递增
    subject = db.Column(db.String(50), nullable=False)  # 科目，不能为空
    duration = db.Column(db.Integer, nullable=False)    # 时长(分钟)
    content = db.Column(db.String(200))                 # 学习内容
    date = db.Column(db.Date, default=datetime.now)     # 日期，默认为今天

    # 方便调试时打印对象显示内容
    def __repr__(self):
        return f'<StudyRecord {self.subject}>'


@app.route('/')
def index():
    # 尝试从数据库查询所有学习记录
    # 相当于 SQL: SELECT * FROM study_record;
    records = StudyRecord.query.all()
    
    # 渲染模板，并把 records 数据传给 HTML
    return render_template('index.html', records=records)

# 6. 程序入口
if __name__ == '__main__':
    # 这一步非常关键：应用启动前，自动创建数据库文件和表
    # 如果 tracker.db 不存在，它会自动创建；如果存在，则跳过
    with app.app_context():
        db.create_all()
        print(">>> 数据库连接成功！表结构已就绪。")
    
    # 启动 Flask 开发服务器 (Debug模式，修改代码自动重启)
    app.run(debug=True)


