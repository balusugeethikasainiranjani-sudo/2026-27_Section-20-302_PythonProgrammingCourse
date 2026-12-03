# Multiple Inheritance
class Father:
    def father_name(self):
        print("Father Name: Ravi")

class Mother:
    def mother_name(self):
        print("Mother Name: Lakshmi")

class Child(Father, Mother):
    def child_name(self):
        print("Child Name: Geethika")


print("Multiple Inheritance:")
c = Child()
c.father_name()
c.mother_name()
c.child_name()


# Multilevel Inheritance
class Grandfather:
    def grandfather_name(self):
        print("Grandfather Name: Krishna")

class Parent(Grandfather):
    def parent_name(self):
        print("Parent Name: Ramesh")

class Son(Parent):
    def son_name(self):
        print("Son Name: Arjun")


print("\nMultilevel Inheritance:")
s = Son()
s.grandfather_name()
s.parent_name()
s.son_name()