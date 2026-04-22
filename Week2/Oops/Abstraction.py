from abc import ABC, abstractmethod

# Abstract class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass  

# Child class
class Dog(Animal):

    def sound(self):
        print("Dog barks")

d1 = Dog()
d1.sound()