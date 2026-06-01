class Employee:
    company_name = "Bitcode technologies"  # class level variable
    total_emp_count = 0

    def __init__(self, name, emp_id, salary):
        self.name = name  # object specific  ---> instance variable
        self.emp_id = emp_id
        self.salary = salary
        Employee.total_emp_count += 1          #accessing class level variable from method

    def display_emp_details(self):
        print("Employee Name: {} and emp id : {}".format(self.name, self.emp_id))

    #modification of data by methods
    def salary_calculation(self, percentage) -> float:
        self.salary += (percentage * (self.salary / 100))
        return self.salary

    #decorator
    @classmethod
    def display_company_details(cls):
        print("Employee company name : {}".format(cls.company_name))
        print("Total emp count : {}".format(cls.total_emp_count))

e1 = Employee("Dhanashri", 34345, 30000.00)
e1.display_emp_details()
sal_emp_1 = e1.salary_calculation(30)
print(sal_emp_1)
# print(Employee.total_emp_count)
Employee.display_company_details()

Employee.company_name = "Abc"

e2 = Employee("Vishal", 90908, 56000.00)
e2.display_emp_details()
sal_emp_2 = e2.salary_calculation(15)
print(sal_emp_2)
# print(Employee.total_emp_count)
Employee.display_company_details()              #class method called on Employee class directly

e3 = Employee("Pooja", 93318, 45000.00)
e3.display_emp_details()
sal_emp_3 = e3.salary_calculation(23)
print(sal_emp_3)
# print(Employee.total_emp_count)
Employee.display_company_details()