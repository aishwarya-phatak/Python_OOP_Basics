from Person import Person

class Student(Person):
    def __init__(self, roll_number, course_id, name, age, gender):
        super().__init__(name, age, gender)
        self.roll_number = roll_number
        self.course_id = course_id

    def display(self):
        print("Roll Number: {}".format(self.roll_number))