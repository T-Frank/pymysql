import pathlib
import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tool.readFile import *

def getUrl():
    '''
    #方法一: 读取根目录配置文件获取
    data = readIniPro('target')
    path = data['url']
    '''
    #方法二:灵活获取配置文件
    Path  = pathlib.Path(__file__).parent.parent
    Path = Path.joinpath("config.ini")
    data = readIni(Path, 'target')
    path = data['url']
    return path

#登录操作
def getLogin(driver):
    driver.get(getUrl())
    driver.implicitly_wait(10)
    print(f'登录的cookies--->>>>>>>:{driver.get_cookies()}')
    print(f'登录的sessionid--->>>>>>>:{driver.session_id}')
    ele = driver.find_element(By.ID, "sb_form_q")
    ele.clear()
    ele.send_keys("python")
    ele.send_keys(Keys.ENTER)
    ele.submit()
#注册操作
def getRegister(driver):
    time.sleep(2)
    driver.get(getUrl())
    driver.implicitly_wait(5) #隐性等待，兜底存在
    print(f'注册的cookies--->>>>>>>:{driver.get_cookies()}')
    webWait = WebDriverWait(driver, 10)
    ele = webWait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='sb_form_q']")))
    time.sleep(2)
    ele.clear()
    ele.send_keys("Java")
    ele.submit()

#获取订阅
def getSub(driver):
    webWait = WebDriverWait(driver, 10)
    webWait.getelement(By.XPATH, "//a[text()='sub']").click()
