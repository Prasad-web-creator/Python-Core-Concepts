

class User:
    def __init__(self):
        self.user = []
        self.user_id = 0
        
    def add_user(self,obj):
        self.user_id += 1
        obj["id"] = self.user_id
        self.user.append(obj)
        
    def user_list(self):
        if self.user: print(self.user)
        else : print("User lists is empty")
        
    def filter_user(self,id):
        if id>0 and len(self.user)>=id : print(self.user[id-1])
        else : print(f"No Data having the id : {id}")

u1 = User()
u1.user_list()
u1.filter_user(1)
        

        