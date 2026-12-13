from Generators.Processors.Processor import Processor


class Greatest(Processor):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer, underlyingGenerators)

    def Summarize(self, verboseInput):
        return max(verboseInput)