from Person import Person

class Employee1(Person):
    def __init__(self, emp_id, emp_salary, name, age, gender):
        super().__init__(name, age, gender)
        print("Employee 1 Derived class init block called")
        self.emp_id = emp_id
        self.emp_salary = emp_salary

    def display(self):
        print("Employee 1 Derived class display method")
        super().display()
        print("Employee id: {} and Salary: {}"
              .format(self.emp_id, self.emp_salary))