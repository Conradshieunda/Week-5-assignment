class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        pass  # This will be overridden by subclasses
    
    def speak(self):
        pass

# Different animals with different move() implementations
class Bird(Animal):
    def move(self):
        return f"{self.name} is flying! 🕊️"
    
    def speak(self):
        return "Chirp chirp! 🐦"

class Fish(Animal):
    def move(self):
        return f"{self.name} is swimming! 🐠"
    
    def speak(self):
        return "Blub blub! 🌊"

class Dog(Animal):
    def move(self):
        return f"{self.name} is running! 🐕"
    
    def speak(self):
        return "Woof woof! 🦴"

class Snake(Animal):
    def move(self):
        return f"{self.name} is slithering! 🐍"
    
    def speak(self):
        return "Hiss hiss! 🐍"

# Vehicle hierarchy with polymorphic move()
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def move(self):
        pass
    
    def honk(self):
        return "Beep beep! 📢"

class Car(Vehicle):
    def move(self):
        return f"{self.brand} {self.model} is driving on the road! 🚗"
    
    def honk(self):
        return "Honk honk! 🚗"

class Airplane(Vehicle):
    def move(self):
        return f"{self.brand} {self.model} is flying in the sky! ✈️"
    
    def honk(self):
        return "Loud airplane horn! 🛩️"

class Boat(Vehicle):
    def move(self):
        return f"{self.brand} {self.model} is sailing on water! ⛵"
    
    def honk(self):
        return "Foghorn sound! 🚢"

class Bicycle(Vehicle):
    def move(self):
        return f"{self.brand} {self.model} is pedaling on the path! 🚴"
    
    def honk(self):
        return "Ring ring! 🔔"

# Demonstration of polymorphism
print("\n=== ANIMAL POLYMORPHISM DEMO ===")
animals = [
    Bird("Robin"),
    Fish("Nemo"),
    Dog("Buddy"),
    Snake("Python")
]

for animal in animals:
    print(animal.move())
    print(animal.speak())

print("\n=== VEHICLE POLYMORPHISM DEMO ===")
vehicles = [
    Car("Toyota", "Camry"),
    Airplane("Boeing", "747"),
    Boat("Yamaha", "Speedboat"),
    Bicycle("Trek", "Mountain Bike")
]

for vehicle in vehicles:
    print(vehicle.move())
    print(vehicle.honk())

print("\n=== MIXED POLYMORPHISM DEMO ===")
# All objects with move() method can be treated the same way
movable_objects = [
    Bird("Eagle"),
    Car("Ford", "Mustang"),
    Fish("Goldfish"),
    Airplane("Airbus", "A380"),
    Dog("Rex")
]

print("Everything that can move:")
for obj in movable_objects:
    print(f"→ {obj.move()}")