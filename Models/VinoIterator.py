from Interfaces.Iiterador import Iiterador
from Models.Vino import Vino


class VinoIterator(Iiterador): #como obligo a imple
    def __init__(self, collection:list[Vino]): #o pongo VinoCollection?
        self._position:int
        self._collection = collection
    
    def Primero(self):
        self._position = 0
    
    def Siguiente(self):
        self._position += 1
        
    def HaTerminado(self) -> bool:
        return self._position == len(self._collection)
    
    def Actual(self) -> Vino:
        return self._collection[self._position]
