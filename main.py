import random

class Dice:
    def roll_dice(self ):
        self.num = random.randint(1,6)
        return self.num
    

dice = Dice()

while True:
    print("You rolled", dice.roll_dice())
    again = input("Roll again? (yes/no)").lower()
    if again != "yes":
        print("Thanks for playing!")
        break