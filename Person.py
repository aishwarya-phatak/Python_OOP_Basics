class Person:
    def __init__(self,name,age,gender):
        print("Person Base class init block called")
        self.name = name
        self.age = age
        self.gender = gender

    def display(self):
        print("Person display method called")
        print("name is : {} -- age is : {} -- gender is : {}"
              .format(self.name,self.age,self.gender))