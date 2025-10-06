class Superhero:
    def __init__(self, name, power, secret_identity, energy_level=100):
        self.name = name
        self.power = power
        self.secret_identity = secret_identity
        self.energy_level = energy_level
        self._is_transformed = False  # Encapsulated attribute
    
    def use_power(self):
        if self.energy_level >= 20:
            self.energy_level -= 20
            return f"{self.name} uses {self.power}! ⚡ Energy left: {self.energy_level}"
        else:
            return f"{self.name} is too tired to use {self.power}! 😴"
    
    def transform(self):
        if not self._is_transformed:
            self._is_transformed = True
            return f"{self.secret_identity} transforms into {self.name}! 💫"
        else:
            self._is_transformed = False
            return f"{self.name} returns to being {self.secret_identity}! 👓"
    
    def rest(self):
        self.energy_level = min(100, self.energy_level + 30)
        return f"{self.name} rests and recovers energy! ⚡ Now at {self.energy_level}"
    
    def __str__(self):
        return f"Superhero: {self.name} | Power: {self.power} | Energy: {self.energy_level}"

# Inheritance layer - Specialized superhero types
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, secret_identity, flight_speed):
        super().__init__(name, power, secret_identity)
        self.flight_speed = flight_speed
    
    def use_power(self):  # Polymorphism - overriding parent method
        if self.energy_level >= 15:
            self.energy_level -= 15
            return f"{self.name} flies at {self.flight_speed} mph using {self.power}! 🦸‍♂️ Energy: {self.energy_level}"
        else:
            return f"{self.name} is too tired to fly! 🥱"
    
    def aerial_attack(self):
        return f"{self.name} performs an amazing aerial attack! 💥"

class TechSuperhero(Superhero):
    def __init__(self, name, power, secret_identity, gadget_count):
        super().__init__(name, power, secret_identity)
        self.gadget_count = gadget_count
    
    def use_power(self):  # Polymorphism - different implementation
        if self.gadget_count > 0:
            self.gadget_count -= 1
            return f"{self.name} uses a high-tech gadget! 🛠️ Gadgets left: {self.gadget_count}"
        else:
            return f"{self.name} is out of gadgets! Need to recharge! 🔋"
    
    def build_gadget(self):
        self.gadget_count += 2
        return f"{self.name} builds new gadgets! 🛠️ Total: {self.gadget_count}"

# Demonstration
print("=== SUPERHERO CLASS DEMONSTRATION ===")

# Create superhero instances
superman = FlyingSuperhero("Superman", "Super Strength", "Clark Kent", 2000)
iron_man = TechSuperhero("Iron Man", "Powered Armor", "Tony Stark", 5)
spiderman = Superhero("Spider-Man", "Web Slinging", "Peter Parker")

heroes = [superman, iron_man, spiderman]

# Test the heroes
for hero in heroes:
    print(f"\n{hero}")
    print(hero.transform())
    print(hero.use_power())
    print(hero.use_power())
    
    # Special abilities for specific types
    if isinstance(hero, FlyingSuperhero):
        print(hero.aerial_attack())
    elif isinstance(hero, TechSuperhero):
        print(hero.build_gadget())
    
    print(hero.rest())