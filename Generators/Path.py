from abc import abstractmethod
#
from Generators.Generator import Generator

#A Generator that simulates a series of steps based on other Generators.
class Path(Generator):
    #Sets up the initial state of the Path generator.
    @abstractmethod
    def Start(self):
        self.running=True
        pass

    #Advances the Path generator to the next step in the sequence.
    @abstractmethod
    def Step(self):
        pass

    #Ends the Path generator, performs any necessary cleanup or finalization, and sets its return value.
    #Should be assumed to be called during the last Step call.
    def Return(self, value):
        self.running=False
        self.value=value
        pass

    def Generate(self):
        self.Start()
        while self.running:
            self.Step()
        return self.value
