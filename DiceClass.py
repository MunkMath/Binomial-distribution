from random import randint

class Dice():

    """
    A class representing dice rolls
    """

    def __init__(self, num_sides):
        """
        "num_sides is for dice dimension"
        """

        self.num_sides = num_sides



    def roll(self):
        """
        Returns a random value of a dice roll
        """

        return randint(1,self.num_sides)