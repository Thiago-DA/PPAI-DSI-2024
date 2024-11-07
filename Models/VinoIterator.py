from Interfaces.Iiterador import Iiterador
from Models.Vino import Vino


class VinoIterator(Iiterador):
    def __init__(self, collection:list[Vino]):
        self._position:int
        self._collection = collection
    
    def primero(self):
        self._position = 0
    
    def siguiente(self):
        self._position += 1
        
    def haTerminado(self) -> bool:
        return self._position == len(self._collection)
    
    def actual(self) -> Vino:
        return self._collection[self._position]
