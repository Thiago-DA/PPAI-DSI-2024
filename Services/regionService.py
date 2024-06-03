from Models.RegiónVitivinícola import RegiónVitivinícola
from random import randrange


class RegionService(object):

    """Devuelve algunas regiones"""

    def __init__(self):
        pass

    def crearRegiones(self, nombreProvincia):
        descripciones = [ "Desc1", "Desc2", "Desc3", "Desc4", "Desc5" ]
        regionesBsAs = [
            "RegBsAs1", "RegBsAs2", "RegBsAs3", "RegBsAs4", "RegBsAs5", "RegBsAs6"
        ]
        regionesCatam = [
            "RegCatam1", "RegCatam2", "RegCatam3", "RegCatam4", "RegCatam5", "RegCatam6"
        ]
        regionesChaco = [
            "RegChaco1", "RegChaco2", "RegChaco3", "RegChaco4", "RegChaco5", "RegChaco6"
        ]
        regionesChubut = [
            "RegChubut1", "RegChubut2", "RegChubut3", "RegChubut4", "RegChubut5", "RegChubut6"
        ]
        regionesCórdoba = [
            "RegCórdoba1", "RegCórdoba2", "RegCórdoba3", "RegCórdoba4", "RegCórdoba5", "RegCórdoba6"
        ]
        regionesMendo = [
            "RegMendo1", "RegMendo2", "RegMendo3", "RegMendo4", "RegMendo5", "RegMendo6"
        ]
        regionesParís = [
            "RegParís1", "RegParís2", "RegParís3", "RegParís4", "RegParís5", "RegParís6"
        ]
        regionesLille = [
            "RegLille1", "RegLille2", "RegLille3", "RegLille4", "RegLille5", "RegLille6"
        ]
        regionesBordeaux = [
            "RegBorde1", "RegBorde2", "RegBorde3", "RegBorde4", "RegBorde5", "RegBorde6"
        ]
        regionesDijon = [
            "RegDijon1", "RegDijon2", "RegDijon3", "RegDijon4", "RegDijon5", "RegDijon6"
        ]
        regionesLyon = [
            "RegLyon1", "RegLyon2", "RegLyon3", "RegLyon4", "RegLyon5", "RegLyon6"
        ]
        regionesNantes = [
            "RegNantes1", "RegNantes2", "RegNantes3", "RegNantes4", "RegNantes5", "RegNantes6"
        ]
        regionesChieti = [
            "RegChieti1", "RegChieti2", "RegChieti3", "RegChieti4", "RegChieti5", "RegChieti6"
        ]
        regionesPiamonte = [
            "RegPiamonte1", "RegPiamonte2", "RegPiamonte3", "RegPiamonte4", "RegPiamonte5", "RegPiamonte6"
        ]
        regionesCrotona = [
            "RegCrotona1", "RegCrotona2", "RegCrotona3", "RegCrotona4", "RegCrotona5", "RegCrotona6"
        ]
        regionesPescara = [
            "RegPescara1", "RegPescara2", "RegPescara3", "RegPescara4", "RegPescara5", "RegPescara6"
        ]
        regionesTeramo = [
            "RegTeramo1", "RegTeramo2", "RegTeramo3", "RegTeramo4", "RegTeramo5", "RegTeramo6"
        ]
        regionesFoggia = [
            "RegFoggia1", "RegFoggia2", "RegFoggia3", "RegFoggia4", "RegFoggia5", "RegFoggia6"
        ]
        regionesAtenas = [
            "RegAtenas1", "RegAtenas2", "RegAtenas3", "RegAtenas4", "RegAtenas5", "RegAtenas6"
        ]
        regionesTesalo = [
            "RegTesalo1", "RegTesalo2", "RegTesalo3", "RegTesalo4", "RegTesalo5", "RegTesalo6"
        ]
        regionesPatras = [
            "RegPatras1", "RegPatras2", "RegPatras3", "RegPatras4", "RegPatras5", "RegPatras6"
        ]
        regionesCreta = [
            "RegCreta1", "RegCreta2", "RegCreta3", "RegCreta4", "RegCreta5", "RegCreta6"
        ]
        regionesLarissa = [
            "RegLarissa1", "RegLarissa2", "RegLarissa3", "RegLarissa4", "RegLarissa5", "RegLarissa6"
        ]
        regionesVolos = [
            "RegVolos1", "RegVolos2", "RegVolos3", "RegVolos4", "RegVolos5", "RegVolos6"
        ]
        regionesSidney = [
            "RegSidney1", "RegSidney2", "RegSidney3", "RegSidney4", "RegSidney5", "RegSidney6"
        ]
        regionesDubbo = [
            "RegDubbo1", "RegDubbo2", "RegDubbo3", "RegDubbo4", "RegDubbo5", "RegDubbo6"
        ]
        regionesAdelaida = [
            "RegAdelaida1", "RegAdelaida2", "RegAdelaida3", "RegAdelaida4", "RegAdelaida5", "RegAdelaida6"
        ]
        regionesPerth = [
            "RegPerth1", "RegPerth2", "RegPerth3", "RegPerth4", "RegPerth5", "RegPerth6"
        ]
        regionesBroome = [
            "RegBroome1", "RegBroome2", "RegBroome3", "RegBroome4", "RegBroome5", "RegBroome6"
        ]
        regionesMandurah = [
            "RegMandurah1", "RegMandurah2", "RegMandurah3", "RegMandurah4", "RegMandurah5", "RegMandurah6"
        ]
        
        # Horrible solución lo sé, pero fácil y "rápida"
        listadoRegiones = []
        if nombreProvincia == "Buenos Aires":
            listadoRegiones = regionesBsAs
        elif nombreProvincia == "Catamarca":
            listadoRegiones = regionesCatam
        elif nombreProvincia == "Chaco":
            listadoRegiones = regionesChaco
        elif nombreProvincia == "Chubut":
            listadoRegiones = regionesChubut
        elif nombreProvincia == "Córdoba":
            listadoRegiones = regionesCórdoba
        elif nombreProvincia == "Mendoza":
            listadoRegiones = regionesMendo
        elif nombreProvincia == "París":
            listadoRegiones = regionesParís
        elif nombreProvincia == "Lille":
            listadoRegiones = regionesLille
        elif nombreProvincia == "Bordeaux":
            listadoRegiones = regionesBordeaux
        elif nombreProvincia == "Dijon":
            listadoRegiones = regionesDijon
        elif nombreProvincia == "Lyon":
            listadoRegiones = regionesLyon
        elif nombreProvincia == "Nantes":
            listadoRegiones = regionesNantes
        elif nombreProvincia == "Chieti":
            listadoRegiones = regionesChieti
        elif nombreProvincia == "Piamonte":
            listadoRegiones = regionesPiamonte
        elif nombreProvincia == "Crotona":
            listadoRegiones = regionesCrotona
        elif nombreProvincia == "Pescara":
            listadoRegiones = regionesPescara
        elif nombreProvincia == "Teramo":
            listadoRegiones = regionesTeramo
        elif nombreProvincia == "Foggia":
            listadoRegiones = regionesFoggia
        elif nombreProvincia == "Atenas":
            listadoRegiones = regionesAtenas
        elif nombreProvincia == "Tesalónica":
            listadoRegiones = regionesTesalo
        elif nombreProvincia == "Patras":
            listadoRegiones = regionesPatras
        elif nombreProvincia == "Creta":
            listadoRegiones = regionesCreta
        elif nombreProvincia == "Larissa":
            listadoRegiones = regionesLarissa
        elif nombreProvincia == "Volos":
            listadoRegiones = regionesVolos
        elif nombreProvincia == "Sidney":
            listadoRegiones = regionesSidney
        elif nombreProvincia == "Dubbo":
            listadoRegiones = regionesDubbo
        elif nombreProvincia == "Adelaida":
            listadoRegiones = regionesAdelaida
        elif nombreProvincia == "Perth":
            listadoRegiones = regionesPerth
        elif nombreProvincia == "Broome":
            listadoRegiones = regionesBroome
        elif nombreProvincia == "Mandurah":
            listadoRegiones = regionesMandurah

        regiones = []
        for region in listadoRegiones:
            regiones.append(
                RegiónVitivinícola(
                    region,
                    descripciones[randrange(0, len(descripciones))],
                )
            )
        return regiones 

