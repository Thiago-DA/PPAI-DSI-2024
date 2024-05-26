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
        for nombre in nombresProvincias:
            provincias.append(
                Provincia(nombre, RegionService().crearRegiones())
            )
        return provincias
        
