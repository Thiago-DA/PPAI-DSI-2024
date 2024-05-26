from Models.Pais import Pais


class PaisService(object):

    """Devuelve algunos países"""

    def __init__(self):
        self.crearPaises()

    def crearPaises(self):
        nombresPaises = [ "Argentina", "Francia", "Italia", "Grecia", "Australia" ]
        paises = []
        for nombre in nombresPaises:
            paises.append(Pais(nombre))
        return paises
