class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)


# Creating object
s1 = Student("Geethika", 17)

# Calling method
s1.display()