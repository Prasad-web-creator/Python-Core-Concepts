

class User:
    
    def __init__(self,name,id,age):
        self._name = name
        self.__id = id
        self.age = age
        
    def display(self):
        print(self.__id)
    
    
u = User("ram",1,23)
u.display()

    
    




        
        
