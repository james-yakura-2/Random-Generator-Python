from abc import abstractmethod

class Randomizer:
    @abstractmethod
    def Next(self, min: int, max: int):
        pass

    def __init__(self):
        pass