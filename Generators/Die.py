import Generator

class Die(Generator.Generator):
    def __init__(self, randomizer, sides):
        super().__init__(randomizer)
        self.sides = sides

    def Summarize(self, verboseInput):
        return verboseInput;

    def Generate(self):
        return self.sides[randomizer.Next(0, len(self.sides) - 1)]