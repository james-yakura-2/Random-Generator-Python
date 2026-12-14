from abc import abstractmethod

#A Randomizer is a class that generates random numbers within a specified range. Randomizer is used as a class instead of the built-in random module to allow users to define their own randomization algorithms, such as intentionally biasing randomization to favor flat distributions or sourcing random numbers from external hardware.
class Randomizer:

    #Creates a new random number.
    # <param name="min">The minimum value that can be generated.</param>
    # <param name="max">The maximum value that can be generated.</param>
    # <returns>A random integer between min and max, inclusive.</returns>
    @abstractmethod
    def Next(self, min: int, max: int):
        pass

    def __init__(self):
        pass