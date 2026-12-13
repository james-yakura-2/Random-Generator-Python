from Generators.Processors.Processor import Processor


class Mean(Processor):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer, underlyingGenerators)

    def Summarize(self, verboseInput):
        return sum(verboseInput) / len(verboseInput)