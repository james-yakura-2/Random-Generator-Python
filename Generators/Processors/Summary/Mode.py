from Generators.Processors.Processor import Processor

#A Processor that calculates the mode of the output of its underlying generators.
class Mode(Processor):
     def __init__(self, randomizer, underlyingGenerators):
         super().__init__(randomizer, underlyingGenerators)

     def Summarize(self, verboseInput):
         counts = {}
         for value in verboseInput:
             if value in counts:
                 counts[value] += 1
             else:
                 counts[value] = 1
         max_count = max(counts.values())
         modes = [k for k, v in counts.items() if v == max_count]
         return modes