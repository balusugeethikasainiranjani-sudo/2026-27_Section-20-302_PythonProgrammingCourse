# Parent Class
class Animal:
    def eat(self):
        print("Animal is eating")

# Child Class
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

# Creating object
d = Dog()

# Calling methods
d.eat()
d.bark()