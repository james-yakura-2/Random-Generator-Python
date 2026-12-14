import os
import sys
path=os.path.dirname(__file__)
root=os.path.join(path, "..")
sys.path.append(root)

from Generators.Generator import Generator

#A Generator that modifies the output of one or more underlying generators. Processors can be used to apply transformations, filters, or other operations to the generated values.
class Processor(Generator):
    def __init__(self, randomizer, underlyingGenerators:tuple):
        super().__init__(randomizer)
        self.underlyingGenerators = underlyingGenerators

    def Generate(self):
        value=()
        for generator in self.underlyingGenerators:
            testValue=generator.Generate()
            if isinstance(testValue, tuple):
                value+=testValue
            else:
                value+=(testValue,)
        return value