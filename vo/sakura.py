class Sakura:
    def __init__(self,airport_id=0,username='',password='',sub='',date_time='',update_time=None,msg=''):
        self.airport_id = airport_id
        self.username = username
        self.password = password
        self.sub = sub
        self.date_time = date_time
        self.update_time = update_time
        self.msg = msg


    def __iter__(self):
        yield self.airport_id
        yield self.username
        yield self.password
        yield self.sub
        yield self.date_time
        yield self.update_time
        yield self.msg
