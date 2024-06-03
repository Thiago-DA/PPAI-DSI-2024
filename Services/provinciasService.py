from random import randrange
from Models.Provincia import Provincia
from Services.regionService import RegionService


class ProvinciaService(object):

    """Devuelve algunas provincias"""

    def __init__(self):
        pass

    def crearProvincias(self, nombrePais):
        provinciasArgentina = [ 
            "Buenos Aires", "Catamarca", "Chaco", "Chubut", "Córdoba", "Mendoza", 
        ]
        provinciasFrancia = [ 
            "París", "Lille", "Bordeaux", "Dijon", "Lyon", "Nantes"
        ]
        provinciasItalia = [
            "Chieti", "Piamonte", "Crotona", "Pescara", "Teramo", "Foggia"
        ]
        provinciasGrecia = [ 
            "Atenas", "Tesalónica", "Patras", "Creta", "Larissa", "Volos"
        ]
        provinciasAustralia = [ 
            "Sidney", "Dubbo", "Adelaida", "Perth", "Broome", "Mandurah"
        ]

        listadoProvincias = []
        if nombrePais == "Argentina":
            listadoProvincias = provinciasArgentina
        elif nombrePais == "Francia":
            listadoProvincias = provinciasFrancia
        elif nombrePais == "Italia":
            listadoProvincias = provinciasItalia
        elif nombrePais == "Grecia":
            listadoProvincias = provinciasGrecia
        elif nombrePais == "Australia":
            listadoProvincias = provinciasAustralia

        provincias = []
        for provincia in listadoProvincias:
            provincias.append(
                Provincia(provincia, RegionService().crearRegiones(provincia))
            )
        return provincias
        
