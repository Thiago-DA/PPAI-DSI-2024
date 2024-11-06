from datetime import date


class Reseña(object):

    """Devolución realizada por cada usuario para un vino"""

    def __init__(self, puntaje:int, esPremium:bool, fechaReseña:date, comentario:str, tipoReseña:str):
        self._puntaje = puntaje
        self._esPremium = esPremium
        self._fechaReseña = fechaReseña
        self._tipoReseña = tipoReseña
        self._comentario = comentario
        

    @property
    def puntaje(self) -> float:
        return self._puntaje

    @puntaje.setter
    def puntaje(self, value: float):
        self._puntaje = value


    @property
    def fechaReseña(self) -> date:
        """dd/mm/yyyy, Cuándo se realizó la reseña"""
        return self._fechaReseña

    @fechaReseña.setter
    def fechaReseña(self, value: date):
        self._fechaReseña = value


    @property
    def tipoReseña(self) -> str:
        """Ni idea qué tipos puede haber"""
        return self._tipoReseña

    @tipoReseña.setter
    def tipoReseña(self, value: str):
        self._tipoReseña = value


    @property
    def comentario(self) -> str:
        return self._comentario

    @comentario.setter
    def comentario(self, value: str):
        self._comentario = value


    @property
    def esPremium(self) -> bool:
        """Solo es premium si fue realizada por un sommelier"""
        return self._esPremium


    @esPremium.setter
    def esPremium(self, value: bool):
        self._esPremium = value
        

    def tieneFechaEnPeriodo(self, fechaDesde, fechaHasta):
        """
        Valida que las fechas correspondientes
        a cada reseña estén dentro
        del período ingresado por pantalla
        """
        return fechaDesde <= self.fechaReseña <= fechaHasta


    def sosDeEnófilo(self):
        """No la utilizamos """
        pass


    def sosDeSommelier(self):
        """No la utilizamos """
        pass

