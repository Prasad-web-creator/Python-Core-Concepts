
# Encapsulation

class Student:
    def __init__(self,name,id,gender):
        self.__name = name # Private
        self._id = id # Protected
        self.gender = gender # Public
        
    def changeName(self,name):
        self.__name = name

    def display(self):
        print(f"Name : {self.__name}\nId : {self._id}\nGender : {self.gender}")
    
    
s1 = Student("ram",1,"Male")
print(s1.gender)
print(s1._id)
#print(s1.name) we cant see the private variables
s1.changeName("ravi")
s1.display()

        
    