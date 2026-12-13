from Generators.Processors import Processor


class Median(Processor):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer, underlyingGenerators)

    def Summarize(self, verboseInput):
        sortedInput = sorted(verboseInput)
        length = len(sortedInput)
        if length % 2 == 0:
            mid1 = sortedInput[length // 2 - 1]
            mid2 = sortedInput[length // 2]
            return (mid1 + mid2) / 2
        else:
            return sortedInput[length // 2]