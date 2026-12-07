class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, "is eating")


class Dog(Animal):
    def bark(self):
        print(self.name, "says woof")


d = Dog("tommy")

d.eat()
d.bark()

# multiple 
class Flyer:
    def fly(self):
        print("Flying")


class Swimmer:
    def swim(self):
        print("Swimming")


class Duck(Flyer, Swimmer):
    def show(self):
        print("Duck can fly and swim")


d1 = Duck()

d1.fly()
d1.swim()
d1.show()

## multilevel
class Animal:
    def speak(self):
        print("Animal can make sounds")

class Dog(Animal):
    def bark(self):
        print("Dog can bark")

class Puppy(Dog):
    def weep(self):
        print("Puppy can weep")

# Object
p = Puppy()

p.speak()
p.bark()
p.weep()

## hierarchical
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


class Cat(Animal):
    def meow(self):
        print("Cat is meowing")


d = Dog()
d.eat()
d.bark()

c = Cat()
c.eat()
c.meow()

## hybrid
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


class Cat(Animal):
    def meow(self):
        print("Cat is meowing")


class Puppy(Dog, Cat):
    def play(self):
        print("Puppy is playing")


p = Puppy()
p.eat()
p.bark()
p.meow()
p.play()
