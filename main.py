from employee import Employee
from manager import Manager

employees = []

while True:
    print("\n Emplyee Management System ")
    print("1. Add Employee")
    print("2. Add Manager")
    print("3. View Employees")
    print("4. Save Data")
    print("5. Exit")

    choice = input("Enter Choice..")

    if choice == "1":
        try:
            emp_id = int(input("Enter Employee Id: "))
            name = input("Enter Name of Employee: ")
            salary = float(input("Enter Salary of Employee: "))

            emp = Employee(emp_id,name,salary)

            employees.append(emp)
            print("Employee Added Successfully") 
        except ValueError:
            print("Invalid Input")

    elif choice == "2":
         try:
             emp_id = int(input("Enter Employee Id: "))
             name = input("Enter Name of Manager: ")
             salary = float(input("Enter Salary of Manager: "))
             department = input("Enter Name of Department: ")
             manager = Manager(emp_id,name,salary,department)
             employees.append(manager)
             print("Manager Added Successfully")
         except ValueError:
             print("Invalid Input")
    
    elif choice == "3":
        if len(employees) == 0:
            print("Employees not found")
        else:
            for emp in employees:
                emp.display_employee()

    elif choice == "4":
        with open("employee.txt","w") as file:
            for emp in employees:
                file.write(
                    f"{emp.emp_id},"
                    f"{emp.name},"
                    f"{emp.salary}\n"
                )
        print("Data Saved successfully")

    elif choice == "5":
        print("Thank You")
        break
    else:
        print("Invalid Choice!")


