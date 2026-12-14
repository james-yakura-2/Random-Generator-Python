from Generators.Processors.Processor import Processor

#A Processor that calculates the least value of the output of its underlying generators.
class Least(Processor):
     def __init__(self, randomizer, underlyingGenerators):
         super().__init__(randomizer, underlyingGenerators)

     def Summarize(self, verboseInput):
         values = self.Generate()
         return min(verboseInput)