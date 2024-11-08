from Interfaces.Iiterador import Iiterador
from Models.Vino import Vino
from datetime import datetime

class VinoIterator(Iiterador):
    # def __init__(self, collection:list[Vino], funcionFiltro:callable):
    #     self._position:int
    #     self._collection = collection
    #     self._funcionFiltro = funcionFiltro
    def __init__(self, collection:list[Vino], fechaDesde:datetime, fechaHasta:datetime):
        self._position:int
        self._collection = collection
        self._fechaDesde = fechaDesde
        self._fechaHasta = fechaHasta

    def primero(self):
        self._position = 0
    
    def siguiente(self):
        self._position += 1
        
    def haTerminado(self) -> bool:
        return self._position == len(self._collection)
    
    #op1
    # def actual(self) -> Vino:
    #     return self._collection[self._position]

    #op2
    def actual(self, checkFiltrer = False) -> Vino:
        
        while not self.haTerminado() and checkFiltrer:
            if self.cumpleFiltro():
                return self._collection[self._position]
            else:
                self.siguiente()
        return None
    #TODO)) VER SI SE PUEDE PASAR FILTRO COMO FUNCION POR PARAMETRO
    # def cumpleFiltro(self): 
    #     self._funcionFiltro()
    #op1
    # def cumpleFiltro(self): 
    #     return self.actual().tieneReseñasPremiumEnPeriodo((self.fechaDesde, self.fechaHasta))
    #op2
    def cumpleFiltro(self):
        vino = self._collection[self._position]
        if vino.tieneReseñasPremiumEnPeriodo(self._fechaDesde, self._fechaHasta):
            vino.calcularPromedioReseñasPremium(self._fechaDesde, self._fechaHasta)
            
            
        