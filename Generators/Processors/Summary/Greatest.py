from Generators.Processors.Processor import Processor

#A Processor that calculates the greatest value of the output of its underlying generators.
class Greatest(Processor):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer, underlyingGenerators)

    def Summarize(self, verboseInput):
        return max(verboseInput)