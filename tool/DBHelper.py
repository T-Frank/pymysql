import configparser
import contextlib

import pymysql


class DBHelper:

    # 生成器函数快速创建上下文管理器.自动处理资源的获取和释放
    @contextlib.contextmanager
    def get_cursor(self,database="python"):
        conn = pymysql.connect(host='localhost',port=3306,user='root',passwd='root',db=database,charset='utf8')
        # pymysql.cursors.DictCursor 非必须，使查询的数据使用字典的方式展示，否则为元组tuple
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        try:
            yield cursor
            conn.commit()
        except Exception as e:
            print(e)
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

    def queryAll(self,cursor:pymysql.cursors.DictCursor,sql,params=None):
        nums = cursor.execute(sql)
        print(f'数据总数: {nums}')
        if nums == 0:
            return None
        results = cursor.fetchall()
        return results
    def queryOne(self,cursor:pymysql.cursors.DictCursor,sql,params=None):
        nums = cursor.execute(sql,params)
        print(f'数据总数: {nums}')
        if nums == 0:
            return None
        results = cursor.fetchone()
        return results

    def queryAny(self,cursor:pymysql.cursors.DictCursor,sql,params=None,size=None):
        nums = cursor.execute(sql,params)
        print(f'数据总数: {nums}')
        if nums == 0:
            return None
        results = cursor.fetchmany(size)
        return results
    def insert(self,cursor:pymysql.cursors.DictCursor,sql,params=None):
        cursor.execute(sql,params)
        # 获取自增主键
        return cursor.lastrowid
    def update(self,cursor:pymysql.cursors.DictCursor,sql,params=None):
        cursor.execute(sql,params)
        # 获取受影响的行数
        return cursor.rowcount
    def delete(self,cursor:pymysql.cursors.DictCursor,sql,params=None):
        cursor.execute(sql,params)
        # 获取受影响的行数
        return cursor.rowcount

if __name__ == '__main__':
    db = DBHelper()
    with db.get_cursor() as cursor:
        sql='select * from user'
        results = db.queryAll(cursor,sql)
        print(results)
        for row in results:
            print(row)

