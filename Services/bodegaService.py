from Models.Bodega import Bodega
from Services.regionService import RegionService
from Services.paisService import PaisService


class BodegaService(object):

    """Devuelve las bodegas que se supone están en la base de datos"""

    def __init__(self):
        pass

    def obtenerBodegas(self):
        bodega1 = Bodega(
            nombre = "El Mendozino",
            coordenadasUbicación = [ -32.89084, -68.82717 ],
            descripción = "Ubicada en la Provincia de Mendoza, " + \
                        "una de las mas importantes del País. " + \
                        "Dicen que su vino es el equivalente al dulce de leche repostero",
            historia = "Fundada el 20/05/2024, en tan solo 5 días gano gran popularidad, "
                     "gracias a la gran calidad de sus vinos y al "
                     "misterioso desaparecimiento de sus competidores en la zona ",
            periodoActualización = "Semanal",
            # región = RegionService().crearRegiones("Mendoza")[0]
            región = PaisService().crearPaises()[0].provincias[5].regiones[0]
        )

        bodega2 = Bodega(
            nombre="Le Deuxième",
            coordenadasUbicación=[48.85341, 2.3488],
            descripción="Ubicada en Paris, Francia, " + \
                        "una de las mas importantes del País. " + \
                        "su vino esta bien, tiene mejor aroma que los habitantes de la ciudad  ",
            historia="Se dice que el viñedo esta en el mismo campo donde fue criada Juana de Arco, " + \
                     "aunque no hay pruebas de ello. ",
            periodoActualización="Bimestral",
            # región = RegionService().crearRegiones("París")[3]
            región = PaisService().crearPaises()[1].provincias[0].regiones[3]
        )

        bodega3 = Bodega(
            nombre="Tagliatelle Congelate",
            coordenadasUbicación=[45.25, 7.9166666666667],
            descripción="Ubicada en Piamonte, Italia, " + \
                        "una de las mas importantes del País. " + \
                        "Su vino es perfecto para acompañar pastas frescas",
            historia="La fundó Roberto Baggio tras retirarse del futbol. ",
            periodoActualización="Bimestral",
            # región = RegionService().crearRegiones("Piamonte")[1]
            región = PaisService().crearPaises()[2].provincias[1].regiones[1]

        )

        bodega4 = Bodega(
            nombre="Διονύσιος",
            coordenadasUbicación=[ 35.309722222222, 24.893333333333 ],
            descripción="Ubicada en Creta, Grecia, " + \
                        "una de las mas importantes del País. " + \
                        "El favorito de Dioniso",
            historia="La receta de su vino mas popular fue creada por un descendiente del rey Minos ",
            periodoActualización="Anual",
            # región = RegionService().crearRegiones("Creta")[4]
            región = PaisService().crearPaises()[3].provincias[3].regiones[4]
        )

        bodega5 = Bodega(
            nombre="El Canguro Borracho",
            coordenadasUbicación=[ -33.86785, 151.20732 ],
            descripción="Ubicada en Sidney, Australia, " + \
                        "una de las mas importantes del País. " + \
                        "Te hace dar vueltas como un boomerang",
            historia="Su vino fue creado accidentalmente mientras " + \
                     "intentaba crear un veneno para arañas (no funcionó, de hecho, atrajo aun mas) ",
            periodoActualización="Trimestral",
            # región = RegionService().crearRegiones("Sidney")[2]
            región = PaisService().crearPaises()[4].provincias[0].regiones[2]
        )

        bodegas = [bodega1, bodega2, bodega3, bodega4, bodega5]

        return bodegas

