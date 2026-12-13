import Randomizer, random

class SystemRandomizer(Randomizer):


    def __init__(self):
        super().__init__()

    def Next(self, min: int, max: int):
        return random.randint(min, max)