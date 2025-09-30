class Bird():
    def walk(self):
        print("hopping around....")
class mammal():
    def walk(self):
        print("jogging around....")
class Movements:
    @classmethod
    def move(cls,thing):
        thing.walk()
bird = Bird()
dog = mammal()

Movements.move(bird)
Movements.move(dog)