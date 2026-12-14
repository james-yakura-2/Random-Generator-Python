

from Generators.Processors.Processor import Processor

#A Processor that locks the output of its underlying generators after the first generation. Subsequent calls to Generate will return the same locked value and will not update any underlying generators.
class Lock(Processor):
    def __init__(self, randomizer, underlyingGenerators):
        super().__init__(randomizer, underlyingGenerators)
        self.locked=False
        self.lockedValue=None

    def Generate(self):
        if not self.locked:
            self.lockedValue=super().Generate()
            self.locked=True
        return self.lockedValue

    #Unlocks the processor, allowing it to generate new values from its underlying generators on subsequent calls to Generate.
    def Unlock(self):
        self.locked=False
        pass

    

    