import random


# this generates 2 random numbers from 1-6
class Dice:
    def roll(self):
        number_1 = random.randint(1,6)
        number_2 = random.randint(1,6)
        return number_1, number_2
    
    
dice = Dice()

print(dice.roll())