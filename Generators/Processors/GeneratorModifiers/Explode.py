from abc import abstractmethod

from Generators.Processors.Processor import Processor

#A Processor that "explodes" the output of underlying generators under specified conditions, meaning that it generates another output recursively if the underlying generator's output meets certain criteria.
#<warning>If Explode is applied to a Lock, it will explode the immutable output of the Lock, producing an infinite loop if the conditions are met. Under no circumstances should Explode be applied downstream of a Lock.</warning>
class Explode(Processor):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer, underlyingGenerators)
    
    #Determines whether to "explode" a given output.
    #<param name="value">The output value to be tested.</param>
    #<return>True if the output should explode, False otherwise.</return>
    @abstractmethod
    def Explode(self, value):
        pass

    def Generate(self):
        output = ()
        for x in self.underlyingGenerators:
            exploding=True
            while exploding:
                value=x.Terse()
                output+=(value,)
                exploding=self.Explode(value)
        return output