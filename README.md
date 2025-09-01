# 🦸 Superhero & Animal Movement Simulator

A Python-based object-oriented programming demonstration showcasing class design, inheritance, and polymorphism through superhero characters and animal/vehicle movement simulations.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Class Structure](#class-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Examples](#examples)
- [Key Concepts Demonstrated](#key-concepts-demonstrated)
- [Contributing](#contributing)
- [License](#license)

## 🌟 Overview

This project contains two main assignments that demonstrate core object-oriented programming principles:

1. **Superhero Class System**: A comprehensive class hierarchy representing different types of superheroes with unique abilities and attributes.

2. **Polymorphism Challenge**: A demonstration of polymorphism through animal and vehicle classes that implement the same `move()` method differently.

## ✨ Features

- **Custom Class Design**: Implemented with constructors, attributes, and methods
- **Inheritance**: Specialized superhero types (FlyingSuperhero, TechSuperhero)
- **Encapsulation**: Private attributes with getter/setter methods
- **Polymorphism**: Same method names with different implementations
- **Interactive Demo**: Ready-to-run demonstration code

## 🏗️ Class Structure

### Superhero Classes
- `Superhero`: Base class with common superhero attributes and methods
- `FlyingSuperhero`: Specialized class for heroes with flight capabilities
- `TechSuperhero`: Specialized class for heroes using technology and gadgets

### Animal Classes (Polymorphism Demo)
- `Animal`: Base class for all animals
- `Bird`, `Fish`, `Cheetah`, `Snake`: Specialized animal classes with unique movement

### Vehicle Classes (Polymorphism Demo)
- `Vehicle`: Base class for all vehicles
- `Car`, `Plane`, `Boat`, `Bicycle`: Specialized vehicle classes with unique movement

## 🔧 Installation

1. Clone or download the project files
2. Ensure you have Python 3.6+ installed
3. No additional dependencies required

## 🚀 Usage

Run the complete demonstration:

```bash
python superhero_simulator.py
```

Or import the classes into your own code:

```python
from superhero_simulator import FlyingSuperhero, TechSuperhero

# Create your own superhero
my_hero = FlyingSuperhero(
    "Thunderbird", "John Eagles", 
    ["Flight", "Weather Control", "Electrokinesis"], 
    88, 1500, "Extreme cold"
)

print(my_hero.use_power("Flight"))
```

## 📖 Examples

### Creating Superheroes
```python
# Create a flying superhero
superman = FlyingSuperhero(
    "Superman", "Clark Kent", 
    ["Flight", "Super Strength", "Heat Vision"], 
    95, 2000, "Kryptonite"
)

# Create a tech superhero
iron_man = TechSuperhero(
    "Iron Man", "Tony Stark",
    ["Flight", "Repulsor Beams", "AI Assistance"],
    85, ["Arc Reactor", "Repulsors", "Jarvis AI"],
    "Power Source Dependency"
)
```

### Demonstrating Polymorphism
```python
# Animals with different movement
animals = [Bird("Robin"), Fish("Goldfish"), Cheetah("Chester")]
for animal in animals:
    print(animal.move())  # Each animal moves differently!
```

## 🎯 Key Concepts Demonstrated

### Object-Oriented Programming Principles
- **Encapsulation**: Private attributes with controlled access methods
- **Inheritance**: Base and derived class relationships
- **Polymorphism**: Same interface, different implementations
- **Abstraction**: Hiding complex implementation details

### Specific Techniques
- Class and instance attributes
- Constructor methods (`__init__`)
- Method overriding
- Getter and setter methods
- String representation (`__str__` method)

## 🤝 Contributing

Feel free to extend this project by:
- Adding new superhero types or abilities
- Creating more animal/vehicle classes
- Implementing additional OOP patterns
- Enhancing the demonstration code

## 📄 License

This project is open source and available under the MIT License.

---

**Happy Coding!** 🎉 Build your own superhero universe and explore the power of polymorphism!
