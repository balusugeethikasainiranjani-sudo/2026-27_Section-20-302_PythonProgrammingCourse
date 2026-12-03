class Student:
    college_name = "ABC Engineering College"

    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    # Instance Method
    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)

    # Class Method
    @classmethod
    def college(cls):
        print("College Name:", cls.college_name)

    # Static Method
    @staticmethod
    def welcome():
        print("Welcome to Python Programming!")


# Creating an object
s1 = Student("Geethika", 101)

# Calling methods
print("Student Details:")
s1.display()

print("\nClass Method:")
Student.college()

print("\nStatic Method:")
Student.welcome()