from abc import abstractmethod

from Generators.Processors.Processor import Processor

# A Processor that includes or excludes results from its underlying Generators based on some specified condition.
class Filter(Processor):

    #Whether or not to include the specified value.
    #<param name="value">The value to test.</param>
    @abstractmethod
    def Filter(self, value):
        pass

    def Generate(self):
        input=super().Generate()
        value=()
        for x in input:
            testValue=x
            if self.Filter(testValue):
                value+=(testValue,)
        return value