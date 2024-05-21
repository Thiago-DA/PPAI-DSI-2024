
"""
    def __init__(self, nombre, coordenadasUbicación, descripción, historia, periodoActualización):
        self._nombre = nombre
        self._coordenadasUbicación = coordenadasUbicación
        self._descripción = descripción
        self._historia = historia
        self._periodoActualización = periodoActualización
"""



"""class bodegaService(object):
    def __init__(self, listaNombre, listaCoordenadasUbicacion, listaDescripcion, listaHistoria,
                 listaPeriodoActualizacion):
        listaNombre = listaNombre
        listaCoordenadasUbicacion = listaCoordenadasUbicacion
        listaDescripcion = listaDescripcion
        listaHistoria = listaHistoria
        listaPeriodoActualizacion = listaPeriodoActualizacion


    @property
    def listaNombre(self) -> list(str):
        return ("Villa Benegas,La Rosa,El Mendozino,Le deuxième,Tagliatelle secche, ")"""
import random
import Models.Bodega
bodega1 = Models.Bodega.Bodega(
    nombre="El Mendozino",
    coordenadasUbicación=(-32.89084, -68.82717),
    descripción="Ubicada en la Provincia de Mendoza, "
                "una de las mas importantes del País. "
                "dicen que su vino es el equivalente al dulce de leche repostero",
    historia="Fundada el 20/05/2024, en tan solo 5 días gano gran popularidad, "
             "gracias a la gran calidad de sus vinos y al "
             "misterioso desaparecimiento de sus competidores en la zona ",
    periodoActualización="Semanal"
)

bodega2 = Models.Bodega.Bodega(
    nombre="Le Deuxième",
    coordenadasUbicación=(48.85341, 2.3488),
    descripción="Ubicada en Paris, Francia, "
                "una de las mas importantes del País. "
                "su vino esta bien, tiene mejor aroma que los habitantes de la ciudad  ",
    historia="Se dice que el viñedo esta en el mismo campo donde fue criada Juana de Arco, "
             "aunque no hay pruebas de ello. ",
    periodoActualización="Bimestral"
)

bodega3 = Models.Bodega.Bodega(
    nombre="Tagliatelle Congelate",
    coordenadasUbicación=(45.25, 7.9166666666667),
    descripción="Ubicada en Piamonte, Italia, "
                "una de las mas importantes del País. "
                "Su vino es perfecto para acompañar pastas frescas",
    historia="La fundó Roberto Baggio tras retirarse del futbol. ",
    periodoActualización="Bimestral"
)

bodega4 = Models.Bodega.Bodega(
    nombre="Διονύσιος",
    coordenadasUbicación=(35.309722222222, 24.893333333333),
    descripción="Ubicada en Creta, Grecia, "
                "una de las mas importantes del País. "
                "El favorito de Dioniso",
    historia="La receta de su vino mas popular fue creada por un descendiente del rey Minos ",
    periodoActualización="Anual"
)

bodega5 = Models.Bodega.Bodega(
    nombre="El Canguro Borracho ",
    coordenadasUbicación=(-33.86785, 151.20732),
    descripción="Ubicada en Sidney, Australia, "
                "una de las mas importantes del País. "
                "Te hace dar vueltas como un boomerang",
    historia="su vino fue creado accidentalmente mientras "
             "intentaba crear un veneno para arañas (no funcionó, de hecho, atrajo aun mas) ",
    periodoActualización="Trimestral"
)

