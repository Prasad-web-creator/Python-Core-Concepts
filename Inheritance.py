# inheritance 
"""
1. single inheritance
2. multiple inheritance
3. multi level inheritance
4. hybrid inheritance
5. hierarchy inheritance
"""

# single inheritance

class Parent():
    def mobile(self):
        print("Parent's Mobile")
        
class Child(Parent):
    def game(self):
        print("Child playing games on their mobile")
        

# Multiple Inheritance

class Mother():
    def mobile(self):
        print("Mother's Mobile")
        
class Father():
    def iphone(self):
        print("Father's Iphone")
        
class Child(Mother,Father):
    def game(self):
        print("Child playing games on their mobile and iphone")
        

# Multi Level Inheritance

class GrandParent():
    def land(self):
        print("Grand Parent's Land")
        
class Parent(GrandParent):
    def house(self):
        print("Parent build an house in the land")

class Child(Parent):
    def play(self):
        print("Child playing in the house")

 
#Hybrid Inheritance

class GrandParent():
    def land(self):
        print("Grand Parents's Land") 
        
class Mother(GrandParent):
    def out_house(self):
        print("Mother build an out house in the land")    
        
class Father(GrandParent):
    def house(self):
        print("Father build an house in the land")
        
class Child(Mother,Father):
    def play(self):   
        print("Child playing games in the land, house and out house")
        
        
# Hierarchy Inheritance 

class Parent():
    def rooms(self):
        print("Parent house contains 3 bedrooms , one room for parents")

class Child1(Parent):
    def room1(self):
        print("Room 1 is taken by their son")
        
class Child2(Parent):
    def room2(self):
        print("Room 2 is taken by their daughter")
    
        
ch1 = Child1()
ch1.rooms()
ch1.room1()

ch2 = Child2()
ch2.rooms()
ch2.room2()

        
        
        