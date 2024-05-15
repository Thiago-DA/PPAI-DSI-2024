from datetime import datetime
from Reseña import Reseña


class Vino(object):

    """Bebida alcohólica a evaluar por el usuario"""

    def __init__(self, nombre, variedad, precioARS, calificaciónPromedio, añada, fechaActualización, imagenEtiqueta, notaDeCataBodega, reseñas):
        self._nombre = nombre
        self._variedad = variedad
        self._precioARS = precioARS
        self._calificaciónPromedio = calificaciónPromedio
        self._añada = añada
        self._fechaActualización = fechaActualización
        self._imagenEtiqueta = imagenEtiqueta
        self._notaDeCataBodega = notaDeCataBodega
        self._reseñas = reseñas
        

    @property
    def nombre(self) -> str:
        """Nombre del vino"""
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def variedad(self) -> str:
        """Variedad del vino"""
        return self._variedad

    @variedad.setter
    def variedad(self, value: str):
        self._variedad = value


    @property
    def precioARS(self) -> float:
        """Precio sugerido en pesos argentinos"""
        return self._precioARS

    @precioARS.setter
    def precioARS(self, value: float):
        self._precioARS = value


    @property
    def calificaciónPromedio(self) -> float:
        """
        Resultado final de la sumatoria de todas las calificaciones
        dividida entre la cantidad de calificaciones
        """
        return self._calificaciónPromedio

    @calificaciónPromedio.setter
    def calificaciónPromedio(self, value: float):
        self._calificaciónPromedio = value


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


    def tieneReseña(self) -> bool:
        """Indica si se realizó al menos una reseña para este vino? """
        # TODO))
        return False


    # Quizás sea mejor devolver un diccionario que sea { reseña: fecha }
    def buscarFechaReseña(self) -> list[datetime]:
        """
        Si un vino tiene una reseña,
        este método pide la fecha en que fue realizada la misma
        """
        fechas = []
        for reseña in self.reseñas:
            fechas.append(reseña.getFechaReseña())

        return fechas

    
    def esReseñaPremium(self, reseñas:list[Reseña]):
        """Comprueba para un conjunto de reseñas, cuáles son premium"""
        for reseña in reseñas:
            pass # Lo dejo acá y voy a dormir
