from datetime import datetime
from Models.Reseña import Reseña


class Vino(object):


    def __init__(self, nombre, varietal, precioARS, añada, fechaActualización, imagenEtiqueta, notaDeCataBodega, reseñas, bodega):
        self._nombre = nombre
        self._varietal = varietal
        self._precioARS = precioARS
        self._añada = añada
        self._fechaActualización = fechaActualización
        self._imagenEtiqueta = imagenEtiqueta
        self._notaDeCataBodega = notaDeCataBodega
        self._reseñas = reseñas
        self._bodega = bodega
        self._promedioPremium = None
        

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def varietal(self) -> str:
        return self._varietal

    @varietal.setter
    def varietal(self, value: str):
        self._varietal = value


    @property
    def precioARS(self) -> float:
        return self._precioARS

    @precioARS.setter
    def precioARS(self, value: float):
        self._precioARS = value


    @property
    def añada(self) -> int:
        return self._añada

    @añada.setter
    def añada(self, value: int):
        self._añada = value


    @property
    def fechaActualización(self) -> datetime:
        return self._fechaActualización

    @fechaActualización.setter
    def fechaActualización(self, value: datetime):
        self._fechaActualización = value


    @property
    def imagenEtiqueta(self) -> str:
        """
        Ubicación en disco de la imagen correspondiente a la etiqueta del vino
        Por ejemplo: C:/Etiquetas/<nombreVino>/etiqueta.png
        """
        return self._imagenEtiqueta

    @imagenEtiqueta.setter
    def imagenEtiqueta(self, value: str):
        self._imagenEtiqueta = value


    @property
    def notaDeCataBodega(self) -> str:
        return self._notaDeCataBodega

    @notaDeCataBodega.setter
    def notaDeCataBodega(self, value: str):
        self._notaDeCataBodega = value


    @property
    def reseñas(self) -> list[Reseña]:
        return self._reseñas

    @reseñas.setter
    def reseña(self, value: list[Reseña]):
        self._reseña = value


    @property
    def promedioPremium(self) -> float|None:
        return self._promedioPremium

    @promedioPremium.setter
    def promedioPremium(self, value: float):
        self._promedioPremium = value


    def tieneReseñasPremiumEnPeriodo(self, fechaDesde, fechaHasta) -> bool:
        for reseña in self.reseñas:
            if reseña.esPremium:
                if reseña.tieneFechaEnPeriodo(fechaDesde, fechaHasta):
                    return True 
        return False

    
    def promediar(self, sumatoria:float, cantidad:float):
        return sumatoria / cantidad


    def calcularPromedioReseñasPremium(self, fechaDesde, fechaHasta):
        puntaje_total = 0
        cantidad_reseñas = 0
        for reseña in self.reseñas:
            if reseña.esPremium:
                if reseña.tieneFechaEnPeriodo(fechaDesde, fechaHasta):
                    puntaje_total += reseña.puntaje
                    cantidad_reseñas += 1

        self.promedioPremium = self.promediar(puntaje_total, cantidad_reseñas)


    def getNombreBodega(self):
        return self._bodega.nombre


    def getRegiónBodega(self):
        return self._bodega.getRegiónBodega()


    def getPaísBodega(self):
        """No lo utilizamos"""
        pass


    def calcularRankinkg(self):
        """No lo utilizamos """
        pass


    def compararEtiqueta(self):
        """No lo utilizamos """
        pass


    def esDeBodega(self):
        """No lo utilizamos """
        pass


    def esDeRegiónVitivinícola(self):
        """No lo utilizamos """
        pass

