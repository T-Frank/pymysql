from selenium.webdriver.common.by import By

from tool.readFile import readIniPro


def getData():
    config = readIniPro('email')
    return config

def getVerifyCode(driver):
    data = getData()
    driver.get(data['gmail'])
    driver.find_element(By.XPATH, "//input[@name='domain']").click()
    driver.find_element(By.XPATH, "//input[@name='dotGmail']").click()
    driver.find_element(By.XPATH, "//input[@name='googleMail']").click()
    driver.find_element(By.XPATH, "//button[@class='btn-lg form-control mb-2 btn btn-primary']").click()
    driver.find_element(By.XPATH, "//button[@name='goBtn']").click()

    driver.find_element(By.XPATH, "//button[@name='reload']").click()
    # 收到邮件，进去邮件** *
    verifyCode = driver.find_elements(By.XPATH, "//table/tbody/tr/td[@class='content-block']")[3].text
    return verifyCode
