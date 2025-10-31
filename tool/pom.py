import configparser

import pymysql
from pymysql.cursors import DictCursor

from vo.airport import Airport


class mysqlOptions:
    '''
    初始化连接，进行封装连接。抛出游标执行sql
    '''
    def __init__(self,config_file:str='../config.ini'):
        config = configparser.ConfigParser()
        config.read(config_file)
        '''
         从JSON文件加载配置
        with open(config_file, 'r') as f:
            config_data = json.load(f)
        '''
        db_config = config["database"]
        self.config = {
            'host': db_config.get('host', 'localhost'),
            'port': int(db_config.get('port', 3306)),
            'user': db_config['user'],
            'password': db_config['password'],
            'database': db_config['db_name'],
            'charset': db_config.get('charset', 'utf8'),
            'cursorclass': DictCursor
        }


    def get_cursor(self):
        # **self.config 字典解包
        conn = pymysql.connect(**self.config)
        cursor = conn.cursor(DictCursor)
        return cursor
    '''
    查询一条数据
    '''
    def queryone(self,cursor:DictCursor,sql):
        cursor.execute(sql)
        fetchone = self.cursor.fetchone()
        return fetchone

    '''
    查询所有数据
    '''
    def queryAll(self,cursor:DictCursor,sql):
        cursor.execute(sql)
        fetchAll = cursor.fetchall()
        return fetchAll


    def insertone(self,cursor:DictCursor,airport:Airport):
        insert_sql = 'insert into airport set name=%s,sub=%s,type=%s,time=%s,app=%s,time=%s,msg=%s'
        params = (airport.name,airport.sub,airport.type,airport.time,airport.app,airport.time,airport.msg)
        cursor.execute(insert_sql,params)

    def updateone(self,cursor:DictCursor,sql,params):
        cursor.execute(sql,params)

if __name__ == '__main__':
    db = mysqlOptions()
    sql = 'select * from user'
    results = db.queryAll(db.get_cursor(),sql)
    for row in results:
        print(row)
