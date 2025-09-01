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
