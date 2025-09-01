class Animal:
    """Base class for all animals"""
    
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
    
    def move(self):
        """Base move method - to be overridden by subclasses"""
        return f"{self.name} moves in some way"
    
    def speak(self):
        """Base speak method"""
        return f"{self.name} makes a sound"

# Polymorphism in action - same method name, different implementations
class Bird(Animal):
    def move(self):
        return f"{self.name} is flying! 🕊️"
    
    def speak(self):
        return f"{self.name} says: Tweet tweet! 🎵"

class Fish(Animal):
    def move(self):
        return f"{self.name} is swimming! 🐠"
    
    def speak(self):
        return f"{self.name} says: Blub blub! 💧"

class Cheetah(Animal):
    def move(self):
        return f"{self.name} is running at 70 mph! 🐆"
    
    def speak(self):
        return f"{self.name} says: Growl! 🐾"

class Snake(Animal):
    def move(self):
        return f"{self.name} is slithering! 🐍"
    
    def speak(self):
        return f"{self.name} says: Hiss! 🎯"

# Vehicle polymorphism example
class Vehicle:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
    
    def move(self):
        return f"{self.name} is moving"

class Car(Vehicle):
    def move(self):
        return f"{self.name} is driving at {self.speed} mph! 🚗"

class Plane(Vehicle):
    def move(self):
        return f"{self.name} is flying at {self.speed} mph! ✈️"

class Boat(Vehicle):
    def move(self):
        return f"{self.name} is sailing at {self.speed} knots! ⛵"

class Bicycle(Vehicle):
    def move(self):
        return f"{self.name} is pedaling at {self.speed} mph! 🚴"
