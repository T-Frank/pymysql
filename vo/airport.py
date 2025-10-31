class Airport:
    #python没有重载。可以使用name='',sub=None..赋予初始值，使得实例化对象可以不需要传递对象
    def __init__(self,name='',sub='',type=None,app='',time='',msg=''):
        self.name = name
        self.sub = sub
        self.type = type
        self.app = app
        self.time = time
        self.msg = msg

    def __str__(self):
        return f'{self.name} {self.type} {self.app} {self.time} {self.msg}'

    def get_info(self):
        return f'{self.name}'
