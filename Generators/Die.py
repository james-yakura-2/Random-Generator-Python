import os
import sys
path=os.path.dirname(__file__)
root=os.path.join(path, "..")
sys.path.append(root)

from Generators.Generator import Generator

#A stateless generator that simulates rolling a die with a specified number of sides.
class Die(Generator):
    #Creates a new Die generator.
    #<param name="randomizer">The randomizer to use for generating random numbers.</param>
    #<param name="sides">A list of the sides of the die. Each side can be any value.</param>
    #<returns>A new Die generator.</returns>
    def __init__(self, randomizer, sides):
        super().__init__(randomizer)
        self.sides = sides

    def Summarize(self, verboseInput):
        return verboseInput;

    def Generate(self):
        return self.sides[self.randomizer.Next(0, len(self.sides) - 1)]