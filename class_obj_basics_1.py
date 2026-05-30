class Employee:
    company_name = "Bitcode technologies"
    def __init__(self,name,emp_id):
        self.name = name
        self.emp_id = emp_id

    def display_emp_details(self):
        print("Employee Name: {} and emp id : {}".format(self.name,self.emp_id))
        print("Employee company name : {}".format(self.company_name))


e1 = Employee("Dhanashri",34345)
e1.display_emp_details()

Employee.company_name = "Abc"

e2 = Employee("Vishal",90908)
e2.display_emp_details()

e3 = Employee("Pooja",93318)
e3.display_emp_details()