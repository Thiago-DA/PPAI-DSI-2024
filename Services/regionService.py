from Models.RegiónVitivinícola import RegiónVitivinícola
from datetime import datetime
from random import randrange


class RegionService(object):

    """Devuelve algunos vinos"""

    def __init__(self):
        pass

    def crearRegiones(self):
        nombresRegiones = [ "Chaco", "Norte", "Sur", "Este", "Oeste" ]
        descripciones = [ "Desc1", "Desc2", "Desc3", "Desc4", "Desc5" ]
        
        regiones = []
        for _ in range(randrange(5, 30)):
            regiones.append(
                RegiónVitivinícola(
                    nombresRegiones[randrange(0, len(nombresRegiones)-1)],
                    descripciones[randrange(0, len(descripciones))],
                )
            )
        return regiones 

