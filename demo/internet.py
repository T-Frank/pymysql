import configparser
import random
import string
import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from datetime import datetime

from service import sakuraSQL
from tool.DBHelper import DBHelper
from vo.sakura import Sakura

configparser = configparser.ConfigParser()
configparser.read('../config.ini')
if 'web' in configparser:
    db_config = configparser['web']
else:
    raise ValueError("缺少 [web] 配置，请检查 config.ini")
db_config = configparser['web']
path = db_config['bingUrl']
#登录操作
def search1(driver):
    driver.get(path)
    driver.implicitly_wait(10)
    ele = driver.find_element(By.ID, "sb_form_q")
    ele.send_keys("python")
    ele.submit()
#注册操作
def search2(driver):
    driver.get(path)
    driver.implicitly_wait(5) #隐性等待，兜底存在
    webWait = WebDriverWait(driver, 10)
    # element_to_be_clickable 不仅保证元素存在，而且还进行点击。确保聚焦
    # webWait.until(EC.presence_of_element_located((By.XPATH, "//*[@id='sb_form_q']")))
    ele = webWait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='sb_form_q']")))
    ele.click() #聚焦
    ele.clear()
    ele.send_keys("Java")
    # 再次确认元素仍处于聚焦状态（防止页面动态变化）
    ele.send_keys(Keys.RETURN)

#获取订阅
def getSub(driver):
    webWait = WebDriverWait(driver, 10)
    webWait.getelement(By.XPATH, "//a[text()='sub']").click()



def userinfo(user=None):
    all_chars = string.ascii_lowercase +  string.digits
    user.username= ''.join(random.choice(all_chars) for _ in range(10))

def userinfo2(user: Sakura):
    user.password  = ''.join(random.sample(string.ascii_letters + string.digits, 8))


user = Sakura(username='aaa',password='bbb')

db = DBHelper()
date_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

if __name__ == '__main__':
    with  db.get_cursor() as cursor:
        result = sakuraSQL.queryOne()
        start = result['date_time']
        # endtime = datetime.strptime(date_time, "%Y-%m-%d %H:%M:%S")
        endtime = datetime.now()
        times = endtime  - start
        print(type(start))
        print(round(times.total_seconds()/(3600*24),2))
