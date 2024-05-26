from Models.Vino import Vino 
from Services.reseñaService import ReseñaService
from datetime import datetime
from random import randrange


class VinoService(object):

    """Devuelve algunos vinos"""

    def __init__(self):
        self.crearVinos()

    def crearVinos(self):
        nombresVinos = [ "Humanao", "Amalaya", "Cafayate", "Colomé", "Los Cardones", "Toro" ]
        variedadesVinos = [ "Tinto", "Blanco", "Rosado", "Espumoso" ]
        preciosVinos = [ 1000, 3500, 5000, 2800, 8000, 500 ]
        añadasVinos = [ 0, 1, 2, 3, 4, 5, 10, 15, 20 ] 
        fechasActu = [
            datetime(2024, 1, 5, 15, 30, 5), datetime(2022, 5, 4, 3, 2, 1),
            datetime(2020, 2, 10, 18, 23, 59), datetime(2024, 5, 29, 9, 44, 31),
            datetime(2024, 3, 1, 12, 58, 0), datetime(2023, 9, 9, 19, 39, 59)
        ]
        imagenesEtiqueta = [ "img1", "img2", "img3", "img4", "img5" ]
        notasCata = [ "nota1", "nota2", "nota3", "nota4", "nota5" ]
        reseñas = ReseñaService().crearReseñas()
        
        vinos = []
        for _ in range(randrange(5, 30)):
            vinos.append(
                Vino(
                    nombresVinos[randrange(0, len(nombresVinos)-1)],
                    variedadesVinos[randrange(0, len(variedadesVinos))],
                    preciosVinos[randrange(0, len(preciosVinos)-1)],
                    añadasVinos[randrange(0, len(añadasVinos)-1)],
                    fechasActu[randrange(0, len(fechasActu)-1)],
                    imagenesEtiqueta[randrange(0, len(imagenesEtiqueta)-1)],
                    notasCata[randrange(0, len(notasCata)-1)],
                    reseñas[randrange(0, len(reseñas)-1)],
                )
            )
        return vinos 

