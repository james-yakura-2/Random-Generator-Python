import Generator

class Processor(Generator):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer)
        self.underlyingGenerators = underlyingGenerators

    def Generate(self):
        return [generator.Generate() for generator in self.underlyingGenerators]