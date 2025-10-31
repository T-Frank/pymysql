import random
import string
from datetime import datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from service.sakuraSQL import sakura_queryone
from tool.readFile import readIniPro, writeIni
from vo.sakura import Sakura


def getData():
    config = readIniPro('airport-sakura')
    return config


def verifyUser():
    result = sakura_queryone()
    if result is None:
        return False
    date_time = result['date_time']
    now = datetime.now()
    times = now - date_time
    #注册时间超过一天 times.days > 1
    if times.total_seconds() > 24*60*60:
        return True
    data = {
        'airport-sakura':{'username':result['username'],'password':result['password']}
    }
    writeIni('../config.ini',data)
    return False
def getLogin(driver,user: Sakura):
    #过期，重新注册
    if verifyUser():
        getRegister(driver,user)
        return
    #获取登录信息
    data = getData()
    driver.get(data['url'])
    #填写用户名
    username = driver.find_element(By.XPATH, "/html/body/agl-root/div/agl-auth/div/div/main/agl-auth-login/form/div[2]/agl-text-field[1]/div/input")
    username.send_keys(data['username'])
    #填写密码
    password = driver.find_element(By.XPATH, "/html/body/agl-root/div/agl-auth/div/div/main/agl-auth-login/form/div[2]/agl-text-field[2]/div[1]/input")
    password.send_keys(data['password'])
    #点击登录
    submitBtn = driver.find_element(By.XPATH, "//button[@class='state-layer-trigger']/div[@class='content']")
    submitBtn.click()
    user.username = data['username']
    user.password = data['password']
def getRegister(driver,user: Sakura):
    data = getData()
    driver.get(data['reigster_url'])
    #注册邮箱 skyfly@gmail.com
    all_characters = string.ascii_lowercase
    random_string = ''.join(random.choice(all_characters) for _ in range(10))
    userName = random_string + '@gmail.com'
    usernameElement = driver.find_element(By.XPATH, "//input[@name='email']")
    usernameElement.send_keys(userName)
    #勾选同意条款
    checkbox = driver.find_element(By.XPATH, "//div/input[@name='terms']")
    if not checkbox.is_selected():
        # 未选中，则点击复选框
        checkbox.click()
    #下一步
    driver.find_element(By.XPATH, "//button[@class='state-layer-trigger']").click()
    #填写密码
    password = random.randint(10000000, 99999999)
    passwordElement = driver.find_element(By.XPATH, "//input[@name='password']")
    passwordElement.send_keys(password)
    #确认密码
    confirm = driver.find_element(By.XPATH, "//input[@name='password-confirm']")
    confirm.send_keys(password)
    #注册
    driver.find_element(By.XPATH, "//button/div[@class='content']").click()
    #记录用户名密码，进行持久化操作 mibkqztwgz@gmail.com
    print(f"===注册的用户信息===:{userName}\t\t{password}")
    user.username = userName
    user.password = password



def getSub(driver,user=None):
    # 进入主页面。点击查看连接
    # driver.find_element(By.XPATH, "//button[@class='state-layer-trigger ng-tns-c1262363794-1']").click()
    driver.find_element(By.XPATH, "//div/button[@appearance='text']").click()

    try:
        #点击查看链接 任何属性都是@ 未必都是class  F12 控制台$x("")获取到的第一个直接使用，不用添加【0】
        # driver.find_element(By.XPATH, "//button[@appearance='filled']/agl-icon[@class='ng-star-inserted']").click()
        driver.find_element(By.XPATH, "//button[@appearance='filled']").click()


        #获取弹出层的订阅信息
        alert= WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//agl-copyable-text-block/div[@class='text']")))
        # alert = driver.find_element(By.XPATH, "//agl-copyable-text-block/div[@class='text']")
        print(f"订阅链接: {alert.text}")
        if alert.text is None:
            user.msg = "获取订阅信息失败"
        user.sub = alert.text
        user.msg = "获取订阅信息完成"
    except Exception as e:
        user.msg = "获取订阅信息失败"
        print(f"获取订阅信息失败: {e}")
    # # print(f"弹出层内容: {alert.get_attribute('innerText')}")
    # # print(f"弹出层内容: {alert.get_attribute('innerHTML')}")


    # #复制链接，获取剪切板信息
    # icon_copy = driver.find_element(By.XPATH, "//button/agl-icon[@icon='content_copy']")
    # #等待元素可以点击
    # WebDriverWait(driver, 10).until(EC.element_to_be_clickable(icon_copy)).click()
    # clipboard_text = driver.execute_script('''
    # return navigator.clipboard.readText().then(text => text);
    # ''')
    # print(f"剪切板内容: {clipboard_text}")
    # user.sub  = clipboard_text


    # #订阅页面，点击导入clash。非原生弹窗（这种方法不行,提供获取bug解决办法) 这种带数字是变化值，获取元素不能重复使用
    # ele = driver.find_element(By.XPATH, "//button[@class='state-layer-trigger ng-tns-c2566623654-6 ng-tns-c2344655729-3 ng-trigger ng-trigger-Chip ng-star-inserted']")
    # ele.click()
    # try:
    #     WebDriverWait(driver, 3).until(EC.alert_is_present())
    #     alert = driver.switch_to.alert
    # except TimeoutException:
    #     print("未找到弹窗")
    # text = alert.text
    # print(f'订阅提示框内容: {text}')
    # driver.switch_to.alert.dismiss()
    # ele.click()
    # driver.switch_to.alert.accept()

    #可以获取当前页面html源码
    # html = driver.execute_script("return document.documentElement.outerHTML;")
    # print(html)
    # driver.save_screenshot("popup_debug.png")
    # driver.execute_script("alert('Hello, World!');")
    # print(driver.page_source)



