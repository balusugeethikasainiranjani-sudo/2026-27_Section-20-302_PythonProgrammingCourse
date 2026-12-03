# Parent Class
class Animal:
    def sound(self):
        print("Animals make sounds")

# Child Class
class Dog(Animal):
    def sound(self):
        print("Dog barks")

# Creating objects
a = Animal()
d = Dog()

# Calling methods
print("Parent Class:")
a.sound()

print("\nChild Class:")
d.sound()