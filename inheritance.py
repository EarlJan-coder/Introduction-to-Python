# use inheritance to DRY up code, and to create a more logical class structure.

class Mammal:
    def walk(self):
        print("I can Walk")
        
        
class Dog(Mammal):
    def bark(self):
        print("barking")


class Cat(Mammal):
    def purr(self):
        print("purring")


Animal1 = Dog()
Animal2 = Cat()
