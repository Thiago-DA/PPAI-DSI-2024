class Pais(object):

    """País en el que se encuentra una bodega"""

    def __init__(self, nombre):
        self._nombre = nombre
        

    @property
    def nombre(self) -> str:
        """Nombre del país"""
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = value


    def conocerRegion(self):
        """Busca la región a la que pertenece una bodega? """
        # TODO)), aunque creo que se quita igual porque hay que reimplementar esta parte
        pass


    def contarBodegas(self):
        """No lo utilizamos """
        pass
