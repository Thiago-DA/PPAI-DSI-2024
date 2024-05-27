from random import randrange
from Models.Provincia import Provincia
from Services.regionService import RegionService


class ProvinciaService(object):

    """Devuelve algunas provincias"""

    def __init__(self):
        pass

    def crearProvincias(self):
        nombresProvincias = [ 
            "Mendoza", "Córdoba", "París", "Lion", "Venecia",
            "Piamonte","Creta", "Atenas", "Sidney", "Koalandia"
        ]

        provincias = []
        for _ in range(randrange(1,3)):
            provincias.append(
                Provincia(nombresProvincias[randrange(0, len(nombresProvincias))], RegionService().crearRegiones())
            )
        return provincias
        
