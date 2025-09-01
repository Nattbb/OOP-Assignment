# ACTIVITY 1: Superhero Class System
class Superhero:
    """A class representing a superhero with unique powers and abilities"""
    
    # Class attribute - shared by all superheroes
    universe = "Marvel/DC Universe"
    
    def __init__(self, name, secret_identity, powers, strength_level, weakness=None):
        """Constructor to initialize superhero attributes"""
        self.name = name
        self.secret_identity = secret_identity
        self.powers = powers  # List of powers
        self.strength_level = strength_level  # 1-100 scale
        self.weakness = weakness
        self.energy_level = 100
        self._secret_lair = "Undisclosed Location"  # Encapsulated attribute
    
    def use_power(self, power_name):
        """Method to use a specific power"""
        if power_name in self.powers:
            if self.energy_level >= 20:
                self.energy_level -= 20
                return f"{self.name} uses {power_name}! Energy level: {self.energy_level}%"
            else:
                return f"Not enough energy! Current energy: {self.energy_level}%"
        else:
            return f"{self.name} doesn't have the power: {power_name}"
    
    def rest(self):
        """Method to restore energy"""
        self.energy_level = min(100, self.energy_level + 30)
        return f"{self.name} rests. Energy restored to {self.energy_level}%"
    
    def fight_villain(self, villain_strength):
        """Method to simulate a fight with a villain"""
        if self.strength_level > villain_strength:
            return f"{self.name} defeats the villain! 💥"
        elif self.strength_level == villain_strength:
            return "It's a draw! The battle continues... ⚔️"
        else:
            return f"{self.name} is defeated! Needs backup! 🆘"
    
    # Getter method for encapsulated attribute
    def get_secret_lair(self):
        return self._secret_lair
    
    # Setter method for encapsulated attribute
    def set_secret_lair(self, new_location):
        self._secret_lair = new_location
        return f"Secret lair location updated!"
    
    def __str__(self):
        """String representation of the superhero"""
        return f"Superhero: {self.name} (Secret Identity: {self.secret_identity})\nPowers: {', '.join(self.powers)}\nStrength: {self.strength_level}/100"

# Inheritance layer - Specialized superhero types
class FlyingSuperhero(Superhero):
    """A superhero that can fly - inherits from Superhero"""
    
    def __init__(self, name, secret_identity, powers, strength_level, flight_speed, weakness=None):
        super().__init__(name, secret_identity, powers, strength_level, weakness)
        self.flight_speed = flight_speed  # mph
        self.is_flying = False
    
    def take_off(self):
        """Special method for flying superheroes"""
        if "Flight" in self.powers:
            self.is_flying = True
            return f"{self.name} takes off into the sky! 🚀"
        else:
            return f"{self.name} cannot fly!"
    
    def land(self):
        """Landing method"""
        if self.is_flying:
            self.is_flying = False
            return f"{self.name} lands safely. ✨"
        return f"{self.name} is already on the ground."
    
    def use_power(self, power_name):
        """Override use_power method for flying superheroes"""
        if power_name == "Flight" and self.is_flying:
            return f"{self.name} is already flying at {self.flight_speed} mph!"
        return super().use_power(power_name)

class TechSuperhero(Superhero):
    """A superhero that uses technology - inherits from Superhero"""
    
    def __init__(self, name, secret_identity, powers, strength_level, gadgets, weakness=None):
        super().__init__(name, secret_identity, powers, strength_level, weakness)
        self.gadgets = gadgets  # List of gadgets
        self.gadget_energy = 100
    
    def use_gadget(self, gadget_name):
        """Special method for tech superheroes"""
        if gadget_name in self.gadgets:
            if self.gadget_energy >= 15:
                self.gadget_energy -= 15
                return f"{self.name} uses {gadget_name}! Gadget energy: {self.gadget_energy}%"
            else:
                return f"Gadget energy too low! Current: {self.gadget_energy}%"
        else:
            return f"{self.name} doesn't have the gadget: {gadget_name}"
    
    def recharge_gadgets(self):
        """Recharge gadget energy"""
        self.gadget_energy = 100
        return f"Gadgets fully recharged! ⚡"

# ACTIVITY 2: Polymorphism Challenge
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

# DEMONSTRATION CODE
if __name__ == "__main__":
    # Demo for Activity 1: Superhero Class
    print("=" * 50)
    print("ACTIVITY 1: SUPERHERO CLASS DEMO")
    print("=" * 50)

    # Create superhero instances
    superman = FlyingSuperhero(
        "Superman", "Clark Kent", 
        ["Flight", "Super Strength", "Heat Vision", "X-Ray Vision"], 
        95, 2000, "Kryptonite"
    )

    iron_man = TechSuperhero(
        "Iron Man", "Tony Stark",
        ["Flight", "Repulsor Beams", "AI Assistance"],
        85, ["Arc Reactor", "Repulsors", "Jarvis AI", "Missiles"],
        "Power Source Dependency"
    )

    print(superman)
    print(f"\n{superman.use_power('Flight')}")
    print(superman.take_off())
    print(f"Secret Lair: {superman.get_secret_lair()}")

    print("\n" + "="*30)
    print(iron_man)
    print(f"\n{iron_man.use_gadget('Repulsors')}")
    print(f"{iron_man.use_power('Flight')}")

    # Demo for Activity 2: Polymorphism
    print("\n" + "=" * 50)
    print("ACTIVITY 2: POLYMORPHISM DEMO")
    print("=" * 50)

    # Create animal instances
    animals = [
        Bird("Robin", "Forest"),
        Fish("Goldfish", "Pond"),
        Cheetah("Chester", "Savannah"),
        Snake("Python", "Jungle")
    ]

    print("ANIMAL MOVEMENT:")
    for animal in animals:
        print(f"- {animal.move()}")

    print("\nANIMAL SOUNDS:")
    for animal in animals:
        print(f"- {animal.speak()}")

    # Vehicle polymorphism demo
    print("\n" + "="*30)
    print("VEHICLE MOVEMENT:")

    vehicles = [
        Car("Tesla Model S", 120),
        Plane("Boeing 747", 570),
        Boat("Sailboat", 25),
        Bicycle("Mountain Bike", 15)
    ]

    for vehicle in vehicles:
        print(f"- {vehicle.move()}")

    # Polymorphism in action - same method call, different behavior
    print("\n" + "="*30)
    print("POLYMORPHISM IN ACTION:")
    entities = animals + vehicles

    for entity in entities:
        print(f"- {entity.move()}")
