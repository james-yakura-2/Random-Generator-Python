class Generator:
    def __init__(self):
        pass

    @abstractmethod
    def Summarize(self, verboseInput):
        pass

    @abstractmethod
    def Generate(self):
        pass

    def Peek(self):
        return self.Summarize(self.Generate())

    def VerbosePeek(self):
        result=self.Generate()
        return (self.Summarize(result), result)

