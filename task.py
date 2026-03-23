class task:
    def __init__(self,taskid,name,description,prioritytype):
        self.taskid=taskid
        self.name=name 
        self.description=description
        self.prioritytype=prioritytype

    def add_info(self):
        return self.taskid,self.name,self.description,self.prioritytype