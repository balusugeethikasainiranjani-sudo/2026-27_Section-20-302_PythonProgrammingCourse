class Student:
    def __init__(self, name, marks):
        self.name = name          # Public variable
        self._marks = marks       # Protected variable
        self.__grade = "A"        # Private variable

    def display(self):
        print("Student Name:", self.name)
        print("Marks:", self._marks)
        print("Grade:", self.__grade)


# Creating object
s1 = Student("Geethika", 95)

print("Student Details:")
s1.display()

print("\nAccessing Public Variable:")
print("Name:", s1.name)

print("\nAccessing Protected Variable:")
print("Marks:", s1._marks)

print("\nAccessing Private Variable:")
print("Grade:", s1._Student__grade)