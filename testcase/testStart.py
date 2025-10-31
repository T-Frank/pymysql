import pytest

from service.sakura import *

'''
def test_login(driver):
    print("开始测试登录")
    login(driver)


#使用带有登录信息的dirver信息
def test_register(login_driver):
    print("开始测试注册")
    register(login_driver)
'''


def test_sakura_login(driver):
    sakura_login(driver)


def test_sakura_register(driver):
    sakura_register(driver)
