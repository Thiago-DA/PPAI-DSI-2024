from Interfaces.Iiterador import Iiterador
from Models.Reseña import Reseña

class ReseñaIterator(Iiterador):
    # def __init__(self, collection:list[Vino], funcionFiltro:callable):
    #     self._position:int
    #     self._collection = collection
    #     self._funcionFiltro = funcionFiltro
    def __init__(self, collection:list[Reseña]):
        self._position:int
        self._collection = collection


    def primero(self):
        self._position = 0

    
    def siguiente(self):
        self._position += 1

        
    def haTerminado(self) -> bool:
        return self._position == len(self._collection)
    

    def actual(self, filtros=[]) -> Reseña|None:
        if not isinstance(filtros, list):
            raise NotImplementedError

        if len(filtros) == 0:
            return self._collection[self._position]

        try:
            if self.cumpleFiltro(filtros):
                return self._collection[self._position]
            else:
                return None
        except Exception as e:
            print(e)
            raise e


    def cumpleFiltro(self, filtros) -> bool:
        if not isinstance(filtros, list):
            raise NotImplementedError

        reseña = self._collection[self._position]
        return reseña.esPremium and reseña.tieneFechaEnPeriodo(filtros[0], filtros[1])
        
