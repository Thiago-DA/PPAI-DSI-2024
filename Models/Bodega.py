class Bodega(object):

    """Bodega de la cual proviene un vino"""

    def __init__(self, nombre, coordenadasUbicación, descripción, historia, periodoActualización, región):
        self._nombre = nombre
        self._coordenadasUbicación = coordenadasUbicación
        self._descripción = descripción
        self._historia = historia
        self._periodoActualización = periodoActualización
        self._región = región
        

    @property
    def nombre(self) -> str:
        """Nombre de la bodega"""
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def coordenadasUbicación(self) -> list:
        """Lista que contiene latitud y longitud de la ubicación de la bodega"""
        return self._coordenadasUbicación

    @coordenadasUbicación.setter
    def coordenadasUbicación(self, value: list):
        self._coordenadasUbicación = value


    @property
    def descripción(self) -> str:
        """Información sobre la bodega, como ser por qué se destacan, etc"""
        return self._descripción

    @descripción.setter
    def descripción(self, value: str):
        self._descripción = value


    @property
    def historia(self) -> str:
        """Historia de los orígenes de la bodega"""
        return self._historia

    @historia.setter
    def historia(self, value: str):
        self._historia = value


    @property
    def periodoActualización(self) -> str:
        """Ni idea"""
        return self._periodoActualización

    @periodoActualización.setter
    def periodoActualización(self, value: str):
        self._periodoActualización = value


    def getRegiónBodega(self):
        """Obtiene la región en la que se encuentra ubicada la bodega"""
        # Debería devolver el nombre?
        return self._región.nombre


    def contarReseñas(self):
        """No lo utilizamos """
        pass


    def mostrarTodosVinos(self):
        """No lo utilizamos"""
        pass

