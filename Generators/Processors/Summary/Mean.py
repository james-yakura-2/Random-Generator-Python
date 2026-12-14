from Generators.Processors.Processor import Processor

#A Processor that calculates the mean of the output of its underlying generators.
class Mean(Processor):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer, underlyingGenerators)

    def Summarize(self, verboseInput):
        return sum(verboseInput) / len(verboseInput)