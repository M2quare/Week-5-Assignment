# Superhero & Polymorphism Example (Windows-Compatible)

# Assignment 1: Superhero Classes with Inheritance and Encapsulation
class Superhero:
    def __init__(self, name, power, level):
        self.name = name
        self.__power = power  # Encapsulated (private) attribute
        self.level = level

    # Public method to access private power
    def get_power(self):
        return self.__power

    def attack(self):
        print(f"{self.name} attacks using {self.__power}!")

# Inheritance: Child classes with specialized abilities
class FlyingHero(Superhero):
    def fly(self):
        print(f"{self.name} is flying high!")  # Removed emoji for Windows compatibility

class StrongHero(Superhero):
    def lift_heavy_object(self):
        print(f"{self.name} lifts a massive object!")

# Create superhero objects
hero1 = FlyingHero("SkyMan", "Wind Gust", 5)
hero2 = StrongHero("MegaLift", "Super Strength", 7)

# Demonstrate abilities
hero1.attack()
hero1.fly()

hero2.attack()
hero2.lift_heavy_object()


# Activity 2: Polymorphism Challenge
# Animals with same action (move) but different implementations
class Animal:
    def move(self):
        pass  # Generic move method

class Dog(Animal):
    def move(self):
        print("Dog runs")

class Bird(Animal):
    def move(self):
        print("Bird flies")

class Fish(Animal):
    def move(self):
        print("Fish swims")

# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

print("\nAnimal Movements:")
for animal in animals:
    animal.move()
