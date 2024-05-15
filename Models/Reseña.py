from datetime import datetime


class Reseña(object):

    """Devolución realizada por cada usuario para un vino"""

    def __init__(self, puntaje:int, esPremium:bool, fechaReseña:datetime, tipoReseña:str, comentario:str):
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
    def fechaReseña(self) -> datetime:
        """dd/mm/yyyy, Cuándo se realizó la reseña"""
        return self._fechaReseña

    @fechaReseña.setter
    def fechaReseña(self, value: datetime):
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
        """Sólo es premium si fue realizada por un sommelier"""
        return self._esPremium

    @esPremium.setter
    def esPremium(self, value: bool):
        self._esPremium = value
        

    def getFechaReseña(self) -> datetime:
        """Devuelve la fecha en que se realizó una reseña """
        return self.fechaReseña

    # noEsPremium() creo que se quita

    def getPuntaje(self) -> float:
        return self.puntaje


    def sosDeEnófilo(self):
        """No la utilizamos """
        pass


    def sosDeSommelier(self):
        """No la utilizamos """
        pass

