class Animal:
    def sound(self):
        print("Any Sound")
class Cat(Animal):
    def sound(self):
        print("Manjar")
class Dog(Animal):
    def sound(self):
        print("Kutra")
class Horse(Animal):
    def sound(self):
        print("Ghoda")


c = Cat()
c.sound()