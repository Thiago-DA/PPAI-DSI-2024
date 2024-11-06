from Models.Vino import Vino 
from Services.bodegaService import BodegaService
from Services.reseñaService import ReseñaService
from datetime import datetime
from random import randrange


class VinoService(object):

    """Devuelve algunos vinos"""

    def __init__(self):
        pass

    def crearVinos(self):
        nombresVinos = [ "Humanao", "Amalaya", "Cafayate", "Colomé", "Los Cardones", "Toro" ]
        varietalesVinos = [
            "Cabernet Sauvignon", "Cabernet Franc", "Malbec", "Merlot", "Tempranillo",
            "Syrah", "Bonarda", "Pinot Noir", "Petit Verdot", "Sangiovese", "Tannat",
            "Garcacha", "Mencía", "Graciano", "Mazuelo", "Monastrel", "Verdejo negro"
        ]
        preciosVinos = [ 1000, 3500, 5000, 2800, 8000, 500 ]
        añadasVinos = [ 0, 1, 2, 3, 4, 5, 10, 15, 20 ] 
        fechasActu = [
            datetime(2024, 1, 5, 15, 30, 5), datetime(2022, 5, 4, 3, 2, 1),
            datetime(2020, 2, 10, 18, 23, 59), datetime(2024, 5, 29, 9, 44, 31),
            datetime(2024, 3, 1, 12, 58, 0), datetime(2023, 9, 9, 19, 39, 59)
        ]
        imagenesEtiqueta = [ "img1", "img2", "img3", "img4", "img5" ]
        notasCata = [ "nota1", "nota2", "nota3", "nota4", "nota5" ]
        
        vinos = []
        for i in range(randrange(10, 500)):
            vinos.append(
                Vino(
                    nombresVinos[randrange(0, len(nombresVinos)-1)]+str(i),
                    varietalesVinos[randrange(0, len(varietalesVinos))],
                    preciosVinos[randrange(0, len(preciosVinos)-1)],
                    añadasVinos[randrange(0, len(añadasVinos)-1)],
                    fechasActu[randrange(0, len(fechasActu)-1)],
                    imagenesEtiqueta[randrange(0, len(imagenesEtiqueta)-1)],
                    notasCata[randrange(0, len(notasCata)-1)],
                    ReseñaService().crearReseñas(),
                    BodegaService().obtenerBodegas()[randrange(0,4)]
                )
            )
        return vinos 

