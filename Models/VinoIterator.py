from Interfaces.Iiterador import Iiterador
from Models.Vino import Vino
from datetime import datetime

class VinoIterator(Iiterador):
    # def __init__(self, collection:list[Vino], funcionFiltro:callable):
    #     self._position:int
    #     self._collection = collection
    #     self._funcionFiltro = funcionFiltro
    def __init__(self, collection:list[Vino]):
        self._position:int
        self._collection = collection


    def primero(self):
        self._position = 0

    
    def siguiente(self):
        self._position += 1

        
    def haTerminado(self) -> bool:
        return self._position == len(self._collection)
    

    def actual(self, filtros=[]) -> Vino|None:
        if not isinstance(filtros, list):
            raise NotImplementedError

        if len(filtros) == 0:
            return self._collection[self._position]

        while not self.haTerminado():
            try:
                if self.cumpleFiltro(filtros):
                    return self._collection[self._position]
                else:
                    self.siguiente()
            except Exception as e:
                print(e)
                raise e

        return None


    def cumpleFiltro(self, filtros) -> bool:
        if not isinstance(filtros, list):
            raise NotImplementedError

        vino = self._collection[self._position]
        return vino.tieneReseñasPremiumEnPeriodo(filtros[0], filtros[1])
        
