from datetime import datetime
from Models.Reseña import Reseña


class Vino(object):

    """Bebida alcohólica a evaluar por el usuario"""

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
        self._reseñasPremiumEnPeriodo = []
        

    @property
    def nombre(self) -> str:
        """Nombre del vino"""
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def varietal(self) -> str:
        """Variedad del vino"""
        return self._varietal

    @varietal.setter
    def varietal(self, value: str):
        self._varietal = value


    @property
    def precioARS(self) -> float:
        """Precio sugerido en pesos argentinos"""
        return self._precioARS

    @precioARS.setter
    def precioARS(self, value: float):
        self._precioARS = value


    @property
    def añada(self) -> int:
        """Cuántos años tiene de añejamiento el vino"""
        return self._añada

    @añada.setter
    def añada(self, value: int):
        self._añada = value


    @property
    def fechaActualización(self) -> datetime:
        """¿Última vez que se actualizaron los datos del vino?"""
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
        """No sé si refiere a una nota numérica o a una nota escrita"""
        return self._notaDeCataBodega

    @notaDeCataBodega.setter
    def notaDeCataBodega(self, value: str):
        self._notaDeCataBodega = value


    @property
    def reseñas(self) -> list[Reseña]:
        """Reseñas asociadas a un vino"""
        return self._reseñas

    @reseñas.setter
    def reseña(self, value: list[Reseña]):
        self._reseña = value


    @property
    def reseñasPremiumEnPeriodo(self) -> list:
        """doc"""
        return self._reseñasPremiumEnPeriodo

    @reseñasPremiumEnPeriodo.setter
    def reseñasPremiumEnPeriodo(self, value: list):
        self._reseñasPremiumEnPeriodo = value


    def tieneReseña(self) -> bool:
        """Indica si se realizó al menos una reseña para este vino? """
        # Hay que pasar el tipo por parámetro y ver si tiene reseña de ese tipo
        return self.reseñas != []


    def tieneReseñasPremiumEnPeriodo(self, fechaDesde, fechaHasta) -> bool:
        """
        Comprueba que las reseñas de un vino
        hayan sido realizadas en el periodo ingresado por pantalla
        """
        hayReseñaPremium = False
        for reseña in self.reseñas:
            if reseña.esPremium:
                if self.validarFechaEnPeriodo(reseña.fechaReseña, fechaDesde, fechaHasta):
                    self._reseñasPremiumEnPeriodo.append(reseña)
                    hayReseñaPremium = True
        return hayReseñaPremium

    
    def validarFechaEnPeriodo(self, fechaReseña, fechaDesde, fechaHasta):
        """
        Valida que las fechas correspondientes
        a cada reseña estén dentro
        del período ingresado por pantalla
        """
        return fechaDesde <= fechaReseña.date() <= fechaHasta


    def esReseñaPremium(self, reseñas:list[Reseña]) -> list:
        """Para un conjunto de reseñas, devuelve sólo aquellas que son premium"""
        premium = [ reseña for reseña in reseñas if reseña.esPremium ]

        return premium


    def promediar(self, sumatoria:float, cantidad:float):
        """Divide la sumatoria entre la cantidad """
        return sumatoria / cantidad


    def calcularPromedioReseñasPremium(self):
        """
        Para un conjunto de reseñas, calcula el promedio
        del puntaje de dichas reseñas
        """
        puntaje_total = 0
        for reseña in self._reseñasPremiumEnPeriodo:
            puntaje_total += reseña.puntaje

        return self.promediar(puntaje_total, len(self._reseñasPremiumEnPeriodo))


    def getNombreBodega(self):
        """Devuelve el nombre de la bodega que produce el vino """
        return self._bodega.nombre


    def getRegiónBodega(self):
        """Devuelve la región a la que pertenece la bodega que produce el vino """
        return self._bodega.getRegiónBodega()


    def getPaísBodega(self):
        """Devuelve el país al que pertenece la bodega que produce el vino """
        # TODO))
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

