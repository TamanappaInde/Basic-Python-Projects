class Employee:

    company_name = "ABC Tech"

    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
    
    def display_employee(self):
        print("\n Employee Details ")
        print("------------------")
        print(f"Employee Id : {self.emp_id}")
        print(f"Name of Employee : {self.name}")
        print(f"Salary : {self.salary}")
        
    