from Employee1 import Employee1
from Person import Person
from Student import Student

person1 = Person("Pooja",23,"Female")
person1.display()

print("\n --------------- \n")
employee1 = Employee1(1234,
                      345354.3,
                      "Dhanashri",
                      23,
                      "Female")
employee1.display()

employee1.dob = "12/12/1987"
employee1.emp_salary =  676679.6
employee1.display()

print("\n ---------- \n")
print(f"is instance {isinstance(person1,Person)}")
print(f"is instance {isinstance(employee1,Employee1)}")
print(f"is instance {isinstance(employee1,Person)}")

student = Student(1234,
                  78078,
                  "Pranita",
                  23,
                  "Female")


#polymorphism
#A generic method with name as "introduce", which will behave according to the argument passed to it or object passed
def introduce(x):
    x.display()

print("\n ------------ \n")
introduce(person1)
introduce(employee1)
introduce(student)