class Bodega(object):


    def __init__(self, nombre, coordenadasUbicación, descripción, historia, periodoActualización, región):
        self._nombre = nombre
        self._coordenadasUbicación = coordenadasUbicación
        self._descripción = descripción
        self._historia = historia
        self._periodoActualización = periodoActualización
        self._región = región
        

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def coordenadasUbicación(self) -> list:
        return self._coordenadasUbicación

    @coordenadasUbicación.setter
    def coordenadasUbicación(self, value: list):
        self._coordenadasUbicación = value


    @property
    def descripción(self) -> str:
        return self._descripción

    @descripción.setter
    def descripción(self, value: str):
        self._descripción = value


    @property
    def historia(self) -> str:
        return self._historia

    @historia.setter
    def historia(self, value: str):
        self._historia = value


    @property
    def periodoActualización(self) -> str:
        return self._periodoActualización

    @periodoActualización.setter
    def periodoActualización(self, value: str):
        self._periodoActualización = value


    def getRegiónBodega(self):
        # Debería devolver el nombre?
        return self._región.nombre


    def contarReseñas(self):
        """No lo utilizamos """
        pass


    def mostrarTodosVinos(self):
        """No lo utilizamos"""
        pass

