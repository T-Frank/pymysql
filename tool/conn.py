import pymysql

try:
    conn = pymysql.connect(host='localhost', port=3306, user='root', passwd='root', db='python', charset='utf8')
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    # 手动抛异常
    raise Exception('连接超时')
    print('无法继续执行')
except Exception as e:
    print(f'{e}'.center(50, '='))


def query_sql():
    query_sql = 'select name,age,sex from user'
    nums = cursor.execute(query_sql)
    print(f'查询条数：{nums}')
    fetchone = cursor.fetchone()
    print(f"查询拿取第一条: {fetchone}。\n第一条中获取属性Age: {fetchone['age']}")
    fetchmany = cursor.fetchmany(3)
    print(fetchmany)


def insert_sql(user):
    try:
        insert_sql = 'insert into user set name=%s,age=%s,sex=%s,salary=%s'
        params = (user['name'],user['age'],user['sex'],user['salary'])
        cursor.execute(insert_sql,params)
        # 提交
        conn.commit()
    except Exception as e:
        print(e)
        print('回滚数据')
        conn.rollback()
    finally:
        # 关闭游标和数据库连接
        cursor.close()
        conn.close()

def delete_sql(user):
    try:
        delete_sql = 'delete from user where id=%s'
        cursor.execute(delete_sql,user['id'])
        #提交
        conn.commit()
    except Exception as e:
        print(e)
        print('回滚数据')
        conn.rollback()
    finally:
        #关闭游标和数据库连接
        cursor.close()
        conn.close()


def update_sql(user):
    try:
        update_sql = 'update user set age=%s where id=%s'
        cursor.execute(update_sql, (user['salary'], user['id']))
        # 提交
        conn.commit()
    except Exception as e:
        print(e)
        print('回滚数据')
        conn.rollback()
    finally:
        # 关闭游标和数据库连接
        cursor.close()
        conn.close()


query_sql()
