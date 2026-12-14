

from Generators.Processors.Filter.Filter import Filter


class GreaterThan(Filter):
    def __init__(self, randomizer, underlyingGenerators, threshold):
        super().__init__(randomizer, underlyingGenerators)
        self.threshold = threshold

    def Filter(self, value):
        return value > self.threshold