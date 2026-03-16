# Abstraction

from abc import ABC,abstractmethod

class Staff(ABC):
    
    @abstractmethod
    def vacating(self):
        pass
    

class Teacher(Staff):
    def vacating(self):
        print("Teacher vacating the staff room")
        

class Admin(Staff):
    def vacating(self):
        print("Admin is vacating the office")
        
        
# Abstraction without ABC

class Staff():
    def vacating(self):
        raise NotImplementedError("SubClass must implements the vacating()")
    
class Teacher(Staff):
    def vacating(self):
        print("Teacher vacating the staff room")
        

class Admin(Staff):
    def vacating(self):
        print("Admin is vacating the office")
        

t = Teacher()
a = Admin()
s = Staff()
t.vacating()
a.vacating()
s.vacating()
    