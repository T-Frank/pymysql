import time

from vo.airport import Airport
from tool.DBHelper import *


nowTime = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
print(nowTime)
airport = Airport("广州白云机场", "T1", "国际机场", "民航应用", nowTime, "正常运行")
airport = Airport("杭州萧山机场", "T3", "国际机场", "民航应用", nowTime, "正常运行")

db = DBHelper()
#查询
with db.get_cursor() as cursor:
    sql='select * from airport'
    results = db.queryAll(cursor,sql)
    for row in results:
        print(row)
print(f'查询结果--->{len(results)}')
'''
#新增
sql = 'insert into airport(name,sub,type,app,time,msg) values(%s,%s,%s,%s,%s,%s)'
params = ("广州白云机场", "T1", "国际机场", "民航应用", nowTime, "正常运行")
# params = (airport.name,airport.sub,airport.type,airport.app,airport.time,airport.msg)
with db.get_cursor() as cursor:
    results = db.insert(cursor,sql,params)
    print(f'插入结果最终id--->{results}')
'''

'''
# 更新
params = ('樱花机场',1)
with db.get_cursor() as cursor:
    sql="update airport set name = %s where id = %s "
    print(sql)
    results = db.update(cursor,sql,params)
    print(f'更新结果--->{results}')
'''

'''
#删除
params = (results)
with db.get_cursor() as cursor:
    sql="delete from airport where id = %s "
    results = db.delete(cursor,sql,params)
    print(f'删除结果--->{results}')
'''
