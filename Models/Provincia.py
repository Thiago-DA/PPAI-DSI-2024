class Provincia(object):

    """Provincia dentro de un País al que pertenece la bodega"""

    def __init__(self, nombre, regiones):
        self._nombre = nombre
        self._regiones = regiones
        
    @property
    def nombre(self) -> str:
        """Devuelve el nombre de la provincia"""
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    @property
    def regiones(self) -> list:
        return self._regiones

    @regiones.setter
    def regiones(self, value: list):
        self._regiones = value


    def esTuRegión(self, región):
        """Conocer región de la bodega """
        for region in self._regiones:
            if region.esMiRegión(región):
                return True
        return False


    def mostrarRegiones(self):
        """No lo utilizamos"""
        pass


    def contarRegiones(self):
        """No lo utilizamos """
        pass
