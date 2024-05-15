class Provincia(object):

    """Provincia dentro de un País al que pertenece la bodega"""

    def __init__(self, nombre):
        self._nombre = nombre
        
    @property
    def nombre(self) -> str:
        """Devuelve el nombre de la provincia"""
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    def conocerRegion(self):
        """Conocer región de la bodega? """
        # TODO)) aunque creo que se quita
        pass


    def mostrarRegiones(self):
        """No lo utilizamos"""
        pass


    def contarRegiones(self):
        """No lo utilizamos """
        pass
