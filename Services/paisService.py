from Models.Pais import Pais
from Services.provinciasService import ProvinciaService


class PaisService(object):

    """Devuelve algunos países"""

    def __init__(self):
        pass

    def crearPaises(self):
        nombresPaises = [ "Argentina", "Francia", "Italia", "Grecia", "Australia" ]
        paises = []
        for nombre in nombresPaises:
            paises.append(
                Pais(nombre, ProvinciaService().crearProvincias(nombre))
            )
        return paises
