import time

from tool.DBHelper import DBHelper
from vo.sakura import Sakura

db = DBHelper()


def queryOne():
    sql = "select * from airportinfo where airport_id=3 order by date_time desc"
    with db.get_cursor() as cursor:
        result =  db.queryOne(cursor,sql)
    return result

def insert(user:Sakura):
    date_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    user.date_time = date_time
    user.airport_id = 3
    user = tuple(user)
    print(f'插入的用户信息: {user}')
    sql = "insert into airportinfo(airport_id,username,password,sub,date_time,update_time,msg) values(%s,%s,%s,%s,%s,%s,%s)"
    with db.get_cursor() as cursor:
        db.insert(cursor,sql, user)

def update(user:Sakura):
    update_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    user.update_time = update_time
    sql = "update airportinfo set sub=%s,update_time=%s,msg=%s where username=%s"
    parmas = [user.sub,user.update_time,user.msg,user.username]
    with db.get_cursor() as cursor:
        result =db.update(cursor,sql, parmas)
    return result
