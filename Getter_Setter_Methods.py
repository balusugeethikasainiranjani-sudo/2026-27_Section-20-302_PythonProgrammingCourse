class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    # Getter Method
    def get_name(self):
        return self.__name

    def get_marks(self):
        return self.__marks

    # Setter Method
    def set_name(self, name):
        self.__name = name

    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks!")

# Creating object
s1 = Student("Geethika", 85)

# Displaying original values
print("Student Name:", s1.get_name())
print("Student Marks:", s1.get_marks())

# Updating values
s1.set_name("Niranjani")
s1.set_marks(95)

# Displaying updated values
print("\nAfter Updating:")
print("Student Name:", s1.get_name())
print("Student Marks:", s1.get_marks())