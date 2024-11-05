class RegiónVitivinícola(object):

    """Región, dentro de una provincia, a la que pertenece una bodega"""

    def __init__(self, nombre, descripción):
        self._nombre = nombre
        self._descripción = descripción
        

    @property
    def nombre(self) -> str:
        """Nombre de la región"""
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def descripción(self) -> str:
        """Descripción de la región"""
        return self._descripción

    @descripción.setter
    def descripción(self, value: str):
        self._descripción = value


    def getRegión(self) -> str:
        """Devuelve el nombre de la región? O se supone que devuelve al objeto en sí? """
        return self.nombre

    def esMiRegión(self, nombreRegión) -> bool:
        return self.nombre == nombreRegión

    def contarBodegas(self):
        """No lo utilizamos """
        pass

