import os
import sys
path=os.path.dirname(__file__)
root=os.path.join(path, "..")
sys.path.append(root)

from Generators.Generator import Generator

class Processor(Generator):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer)
        self.underlyingGenerators = underlyingGenerators

    def Generate(self):
        return [generator.Generate() for generator in self.underlyingGenerators]