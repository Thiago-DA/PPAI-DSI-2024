class Pais(object):


    def __init__(self, nombre, provincias):
        self._nombre = nombre
        self._provincias = provincias
        

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def provincias(self) -> list:
        return self._provincias

    @provincias.setter
    def provincias(self, value: list):
        self._provincias = value


    def esTuRegión(self, región):
        for provincia in self._provincias:
            if provincia.esTuRegión(región):
                return True
        return False


    def contarBodegas(self):
        """No lo utilizamos """
        pass
