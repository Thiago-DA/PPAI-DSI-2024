class RegiónVitivinícola(object):


    def __init__(self, nombre, descripción):
        self._nombre = nombre
        self._descripción = descripción
        

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def descripción(self) -> str:
        return self._descripción

    @descripción.setter
    def descripción(self, value: str):
        self._descripción = value


    def getRegión(self) -> str:
        return self.nombre

    def esMiRegión(self, nombreRegión) -> bool:
        return self.nombre == nombreRegión

    def contarBodegas(self):
        """No lo utilizamos """
        pass

