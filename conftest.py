import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from page import pageOptions
from service import sakura




# 未登录状态 driver
@pytest.fixture(scope='module')
def driver():
    service = Service(ChromeDriverManager().install())
    options = Options()
    # 禁止自动关闭浏览器
    options.add_experimental_option('detach',True)
    # 去掉“Chrome 正受到自动测试软件控制”的提示条
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    # 3. 反自动化检测 - 去掉 navigator.webdriver 特征
    options.add_argument("--disable-blink-features=AutomationControlled")
    # 4. （可选）一些常见优化
    # options.add_argument("--start-maximized")   # 启动时窗口最大化
    options.add_argument("--disable-gpu")       # 兼容性设置，禁用GPU
    options.add_argument("--no-sandbox")        # 解决Linux下权限问题

    # 5. 偏好设置 (prefs)
    prefs = {
        "profile.default_content_setting_values.clipboard": 1,  # 允许网页访问剪贴板 2是禁止
        "download.default_directory": r"D:\Downloads",         # 默认下载路径
        "profile.default_content_setting_values.notifications": 1  # 禁止弹窗通知
    }
    options.add_experimental_option("prefs", prefs)
    driver = webdriver.Chrome(service=service,options=options)
    driver.implicitly_wait(120)
    yield driver
    # driver.quit()



#已登录状态，有用户信息的driver
@pytest.fixture(scope="module")
def login_driver():
    service = Service(ChromeDriverManager().install())
    options = Options()
    options.add_experimental_option('detach',True)
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--disable-infobars')
    options.add_argument('--disable-automation')
    driver = webdriver.Chrome(service=service,options=options)
    driver.implicitly_wait(60)
    sakura.login(driver)
    yield driver
    # driver.quit()


