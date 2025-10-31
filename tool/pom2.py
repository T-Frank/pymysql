import configparser
import contextlib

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

    @contextlib.contextmanager
    def get_cursor(self):
        # 浅拷贝 不修改原字典元素。config = self.config 会修改config原来的元素
        # config = {**self.config}
        # **self.config 字典解包
        conn = pymysql.connect(**self.config)
        cursor = conn.cursor(DictCursor)
        try:
            yield cursor        #生成器将cursor游标交给with使用。和上下文管理器contextmanager 配合资源管理
            conn.commit()
        except Exception as e:
            print(e)
            conn.rollback()
            #主动抛出异常
            raise e
        finally:
            cursor.close()
            conn.close()

    '''
    查询所有数据
    '''
    def queryAll(self,cursor:DictCursor,sql):
        cursor.execute(sql)
        fetchAll = cursor.fetchall()
        return fetchAll



if __name__ == '__main__':
    db = mysqlOptions()
    with db.get_cursor() as cursor:
        sql='select * from user'
        results = db.queryAll(cursor,sql)
        for row in results:
            print(row)

'''
    #不可以开启上下文管理器
    gen = db.get_cursor() #这样获取的是对象而不是游标。这种获取方式需要 return返回。数据库是有限资源，所以不建议这么获取
    cursor = next(gen)      #获取游标（相当于with块开始）
    sql='select * from user'
    results = db.queryAll(cursor,sql)
    for row in results:
        print(row)
    # next(gen) # 触发资源关闭（相当于with块结束）。容易忘记这个 next() 导致资源泄漏。
    '''
