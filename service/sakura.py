import time

from page import pageOptions,cherryPage
from service.sakuraSQL import *
from vo.sakura import Sakura

user = Sakura()
def login(driver):
    pageOptions.getLogin(driver)


def register(driver):
    pageOptions.getRegister(driver)


def sakura_login(driver):
    cherryPage.getLogin(driver,user)
    print("已登录")
    cherryPage.getSub(driver,user)
    #更新订阅
    sakura_update(user)

def sakura_register(driver):
    cherryPage.getRegister(driver,user)
    print("已注册")
    cherryPage.getSub(driver,user)
    sakura_insert(user)
