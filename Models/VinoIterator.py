from Interfaces.Iiterador import Iiterador
from Models.Vino import Vino

class VinoIterator(Iiterador):
    # def __init__(self, collection:list[Vino], funcionFiltro:callable):
    #     self._position:int
    #     self._collection = collection
    #     self._funcionFiltro = funcionFiltro
    def __init__(self, collection:list[Vino], filtros:list=[]):
        self._position:int
        self._collection = collection
        self._filtros = filtros


    def primero(self):
        self._position = 0

    
    def siguiente(self):
        self._position += 1

        
    def haTerminado(self) -> bool:
        return self._position == len(self._collection)
    

    def actual(self) -> Vino|None:
        if len(self._filtros) == 0:
            return self._collection[self._position]

        try:
            if self._cumpleFiltro(self._filtros):
                return self._collection[self._position]
            else:
                return None
        except Exception as e:
            print(e)
            raise e


    def _cumpleFiltro(self, filtros) -> bool:
        if not isinstance(filtros, list):
            raise NotImplementedError

        vino = self._collection[self._position]
        promedio = vino.calcularPromedioReseñasPremium(filtros[0], filtros[1])
        if promedio is not None:
            return True
        return False
        
