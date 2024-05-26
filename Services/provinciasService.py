from Models.Provincia import Provincia

class ProvinciaService(object):

    """Devuelve algunas provincias"""

    def __init__(self):
        self.crearProvincias()

    def crearProvincias(self):
        nombresProvincias = [ 
            "Mendoza", "Córdoba", "París", "Lion", "Venecia",
            "Piamonte","Creta", "Atenas", "Sidney", "Koalandia"
        ]
        provincias = []
        for nombre in nombresProvincias:
            provincias.append(Provincia(nombre))
        return provincias
        
