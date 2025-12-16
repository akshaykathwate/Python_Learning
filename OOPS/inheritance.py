class Animal:
    def eat(self):
        print("Animal eats food")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

d = Dog()
d.eat()    # inherited
d.bark()   # own method


# 🔹 Types of Inheritance in Python

# Python supports 5 types:

# 1️⃣ Single Inheritance
class Parent:
    def show(self):
        print("This is Parent")

class Child(Parent):
    pass

c = Child()
c.show()

# 2️⃣ Multilevel Inheritance
class Grandparent:
    def house(self):
        print("Grandparent's house")

class Parent(Grandparent):
    def car(self):
        print("Parent's car")

class Child(Parent):
    def bike(self):
        print("Child's bike")

c = Child()
c.house()
c.car()
c.bike()

# 3️⃣ Multiple Inheritance
class Father:
    def skill(self):
        print("Driving")

class Mother:
    def hobby(self):
        print("Cooking")

class Child(Father, Mother):
    pass

c = Child()
c.skill()
c.hobby()

# Note:🔥 Method Resolution Order (MRO) (Python searches left → right.)
# When multiple inheritance exists and methods have the same name, Python follows MRO.


# 4️⃣ Hierarchical Inheritance
# 5️⃣ Hybrid Inheritance

