from Interfaces import Iiterador
from Models import VinoCollection


class VinoIterator(Iiterador): #como obligo a imple
    
    # _posicion: int = None
    # _reverse: bool = False

    # def __init__(self, collection: VinoCollection, reverse: bool = False) -> None:
    #     self._collection = collection
    #     self._reverse = reverse
    #     self._position = -1 if reverse else 0

    # def __next__(self) -> Any:
    #     try:
    #         value = self._collection[self._position]
    #         self._position += -1 if self._reverse else 1
    #     except IndexError:
    #         raise StopIteration()

    #     return value
    def __init__(self, collection:[]): #o pongo VinoCollection?
         self._position = 0
         self._collection = collection

    @property
    def position(self) -> int:
        return self._position

    @position.setter
    def position(self, value: int):
        self._position = value

    @property
    def collection(self) -> []:
        return self._collection
    @collection.setter
    def collection(self, value:[]):
        self._collection = value
    
    
    def Primero(self):
        self._collection = 0
    
    def Siguiente(self):
        if not self.HaTerminado():
            self._position += 1
        
    def HaTerminado(self) -> bool:
        return self.position < len(self.collection)
    
    def Actual(self) -> object:
        self.collection[self.position]
