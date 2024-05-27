from Models.Reseña import Reseña
from datetime import datetime
from random import randrange

class ReseñaService(object):

    """Devuelve algunas reseñas"""

    def __init__(self):
        pass

    def getTiposReseña(self):
        tiposReseña = [ "De Sommelier", "De Amigos", "Normales" ]
        return tiposReseña

    def crearReseñas(self):
        puntajes = [ 8.5, 10, 7.2, 5, 3, 1, 9.8, 6.4, 2 ]
        premium = [ True, False ]
        fechasReseñas = [
                datetime(2021, 1, 7, 15, 15, 14), datetime(2024, 1, 3, 14, 20, 1),
                datetime(2022, 8, 2, 11, 22, 5), datetime(2023, 2, 8, 12, 33, 9),
                datetime(2018, 4, 2, 11, 22, 5), datetime(2020, 9, 12, 12, 33, 9),
                datetime(2024, 11, 2, 11, 22, 5), datetime(2019, 1, 13, 12, 33, 9),
                datetime(2022, 7, 2, 11, 22, 5), datetime(2023, 2, 8, 12, 33, 9),
                datetime(2021, 10, 12, 11, 22, 5), datetime(2024, 2, 8, 12, 33, 9),
        ]
        # [1:] Excluye "De Sommelier" para que no se cree alguna reseña noPremium de sommelier
        tiposReseña = self.getTiposReseña()[1:] 
        comentarios = [ "comentario1", "comentario2", "", "comentario4", "" ]

        reseñas = []
        for _ in range(randrange(5, 30)):
            tipoReseña = tiposReseña[randrange(0, len(tiposReseña)-1)]
            esPremium = premium[randrange(0, 1)]
            if esPremium:
                tipoReseña = "De Sommelier"

            reseñas.append(
                Reseña(
                    puntajes[randrange(0, len(puntajes)-1)],
                    esPremium,
                    fechasReseñas[randrange(0, len(fechasReseñas)-1)],
                    tipoReseña,
                    comentarios[randrange(0, len(comentarios)-1)]
                )
            )
        return reseñas

