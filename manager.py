from employee import Employee

class Manager(Employee):

    def __init__(self, emp_id, name, salary, department):
        super().__init__(emp_id, name, salary)
        self.department = department

    def display_employee(self):
        print("\n Manager Details")
        print("---------------------")
        print(f"Employee Id : {self.emp_id}")
        print(f"Name of Employee : {self.name}")
        print(f"Salary : {self.salary}")
        print(f"Department : {self.department}")

