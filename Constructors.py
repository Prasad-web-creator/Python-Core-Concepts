class Emp :
    def __init__(self,name,id,salary):
        self.emp_name = name.capitalize()
        self.emp_id = id
        self.salary = salary
    
    def empDetails(self):
        print(f"Employee id : {self.emp_id}\nEmployee Name : {self.emp_name}\nEmployee Salary : {self.salary:.2f}")
        
emp1 = Emp("ravi",2,12000.6998)
emp1.empDetails()