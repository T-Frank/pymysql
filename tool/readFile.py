import configparser

import os
from pathlib import Path


#读取配置文件
def readIni(filepath,fileName):
    print(f'读取config.ini的{fileName}数据')
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"找不到配置文件: {filepath}")
    config = configparser.ConfigParser()
    config.read(filepath)
    if fileName in config:
        data = config[fileName]
        return data
    else:
        raise ValueError(f"缺少 [{fileName}] 配置，请检查 config.ini")

#只读取根目录ini文件
def readIniPro(fileName):
    # 获取当前文件所在目录的父目录（即项目根目录）
    BASE_DIR = Path(__file__).parent.parent
    config_path = os.path.join(BASE_DIR, 'config.ini')

    print(f'读取配置文件: {config_path}')

    if not os.path.exists(config_path):
        raise FileNotFoundError(f"找不到配置文件: {config_path}")

    config = configparser.ConfigParser()
    config.read(config_path, encoding='utf-8')
    if fileName in config:
        return config[fileName]
    else:
        raise ValueError(f"缺少 [{fileName}] 配置，请检查 config.ini")

#写入配置文件，修改文件
def writeIni(filepath,data):
    #可以使用相对路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(current_dir, filepath)
    if not os.path.exists(full_path):
        raise FileNotFoundError(f"找不到配置文件: {filepath}")
    # 读取配置文件,判断是否存在secret
    config = configparser.ConfigParser()
    config.read(full_path,  encoding='utf-8')
    #遍历，可以写入多个键值对
    for section, options in data.items():
        if not config.has_section(section):
            config.add_section(section)
        for option, value in options.items():
            config.set(section, option, value)
    with open(filepath, 'w') as configfile:
        config.write(configfile)


