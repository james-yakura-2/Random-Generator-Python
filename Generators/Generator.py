from abc import abstractmethod

class Generator:
    def __init__(self, randomizer):
        self.randomizer = randomizer

    @abstractmethod
    def Summarize(self, verboseInput):
        pass

    @abstractmethod
    def Generate(self):
        pass

    def Terse(self):
        return self.Summarize(self.Generate())

    def Verbose(self):
        value=self.Generate()
        return (self.Summarize(value), value)
    
