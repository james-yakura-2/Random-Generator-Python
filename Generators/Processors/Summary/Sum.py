from Generators.Processors.Processor import Processor

#A Processor that sums the output of its underlying generators.
class Sum(Processor):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer, underlyingGenerators)

    def Summarize(self, verboseInput):
        return sum(verboseInput)