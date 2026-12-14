

from Generators.Processors.GeneratorModifiers.Explode import Explode


class ExplodeIfGreaterThan(Explode):
    def __init__(self, randomizer, underlyingGenerators, threshold):
        super().__init__(randomizer, underlyingGenerators)
        self.threshold = threshold

    def Explode(self, value):
        return value > self.threshold