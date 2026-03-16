
# Polymorphism {over riding , over loading} {run time , compile time}

class math:
    # Method Overloading (Compile-Time)
    def add(self,a,b,c=0): 
        print(a+b+c)
    
class Math(math):
    # Method Overriding (Run-Time)
    def add(self,a,b):
        print(a*b)
        
m1 = Math()
m1.add(1,2,3)

    
        

