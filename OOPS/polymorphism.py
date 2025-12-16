"""
POLYMORPHISM IN PYTHON (ONE FILE – COMPLETE)
-------------------------------------------
Concepts Covered:
✔ Runtime polymorphism (method overriding)
✔ Polymorphism with inheritance
✔ Polymorphism using abstract base class
✔ Duck typing
✔ Operator overloading
✔ Function polymorphism
✔ Simulated method overloading
✔ super() usage
✔ Dynamic binding
✔ isinstance() check
✔ Interview corner cases
"""

from abc import ABC, abstractmethod



# 1️⃣ RUNTIME POLYMORPHISM (METHOD OVERRIDING)

class Animal:
    def sound(self):
        print("Animal makes sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")



# 2️⃣ POLYMORPHISM USING ABSTRACT BASE CLASS

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def area(self):
        print("Area of Rectangle")


class Circle(Shape):
    def area(self):
        print("Area of Circle")



# 3️⃣ DUCK TYPING (NO INHERITANCE)

class Car:
    def move(self):
        print("Car moves on road")


class Boat:
    def move(self):
        print("Boat moves in water")


def start(vehicle):
    # Python only checks method existence, not class
    vehicle.move()



# 4️⃣ OPERATOR OVERLOADING

class Point:
    def __init__(self, x):
        self.x = x

    def __add__(self, other):
        return self.x + other.x



# 5️⃣ FUNCTION POLYMORPHISM (BUILT-IN)

def function_polymorphism():
    print(len("Python"))
    print(len([1, 2, 3]))
    print(len({1, 2, 3}))



# 6️⃣ METHOD OVERLOADING (SIMULATED)

class Calculator:
    def add(self, *args):
        return sum(args)



# 7️⃣ super() + POLYMORPHISM

class Parent:
    def show(self):
        print("Parent show method")


class Child(Parent):
    def show(self):
        super().show()
        print("Child show method")



# 8️⃣ isinstance() + DYNAMIC BINDING

def identify(animal):
    if isinstance(animal, Dog):
        print("Identified as Dog")
    elif isinstance(animal, Cat):
        print("Identified as Cat")
    else:
        print("Unknown Animal")

    animal.sound()


# 9️⃣ INHERITANCE WITHOUT OVERRIDING (CORNER CASE)
class Base:
    def display(self):
        print("Base display")


class Derived(Base):
    pass


# 🔟 MAIN EXECUTION
if __name__ == "__main__":

    print("\n--- Runtime Polymorphism ---")
    animals = [Dog(), Cat(), Animal()]
    for a in animals:
        a.sound()

    print("\n--- Abstract Class Polymorphism ---")
    shapes = [Rectangle(), Circle()]
    for s in shapes:
        s.area()

    print("\n--- Duck Typing ---")
    start(Car())
    start(Boat())

    print("\n--- Operator Overloading ---")
    p1 = Point(10)
    p2 = Point(20)
    print("Point addition:", p1 + p2)

    print("\n--- Function Polymorphism ---")
    function_polymorphism()

    print("\n--- Simulated Method Overloading ---")
    calc = Calculator()
    print(calc.add(10))
    print(calc.add(10, 20))
    print(calc.add(10, 20, 30))

    print("\n--- super() Polymorphism ---")
    child = Child()
    child.show()

    print("\n--- isinstance() & Dynamic Binding ---")
    identify(Dog())
    identify(Cat())

    print("\n--- Inherited Method Without Override ---")
    d = Derived()
    d.display()
