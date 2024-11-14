from Models.Vino import Vino
from Models.Reseña import Reseña
from Models.Bodega import Bodega
from Models.Pais import Pais
from Models.Provincia import Provincia
from Models.RegiónVitivinícola import RegiónVitivinícola
from Data.ConsultorDB import ConsultorDB
from datetime import datetime, date


class Desmaterializador:
    def __init__(self):
        self._DB = ConsultorDB()


    def desMaterializarVinos(self):
        # Retorna una lista con tuplas
        vinosDesmat = self._DB.getVinosFull()
        vinosObj=[]
        for v in vinosDesmat:
            # Cada índice de la tupla se corresponde con la posición
            # en que se pidió el valor en la consulta a la BD (ver método getVinosFull)
            idVino = v[0]
            nombreV = v[1]
            varietalV = v[2]
            precioV = v[3]
            añadaV = v[4]
            fechaActuV = v[5]
            imgEtiquetaV = v[6]
            notaCataV = v[7]
            nombreBodV = v[8]
            latUbiBodV = v[9]
            longUbiBodV = v[10]
            descBodV = v[11]
            historiaBodV = v[12]
            perActuBodV = v[13]
            nombreRegBodV = v[14]
            descRegBodV = v[15]

            datosRegion = [nombreRegBodV, descRegBodV]
            datosBodega = [nombreBodV, latUbiBodV, longUbiBodV, descBodV, historiaBodV, perActuBodV]
            bodegaVino = self.desMaterializarDatosBodega(datosBodega, datosRegion)

            nuevoObjVino = Vino(
                nombreV, varietalV, precioV, añadaV, fechaActuV, imgEtiquetaV, notaCataV, bodegaVino
            )
            reseñasVino = self.desMaterializarReseñasDeVino(idVino, nuevoObjVino)
            for reseña in reseñasVino:
                nuevoObjVino.añadirReseña(reseña)
            vinosObj.append(nuevoObjVino)
        return vinosObj


    def desMaterializarReseñasDeVino(self, idVino, vino):
        reseñasDesmat = self._DB.getReseñasDeVino(idVino)
        reseñasObj = []
        for r in reseñasDesmat:

            esPremium = False
            if r[1] == 1:
                esPremium = True

            fechaReseña = datetime.strptime(r[2], "%Y-%m-%d").date()

            # La lista tiene índices de 0 a 2, pero en la BD cada
            # tipo está asociado a un número de 1 a 3, por eso restamos 1
            tipoReseña = self.desMaterializarTiposReseña()[r[4] - 1]
            comentarioRes = r[3]
            reseñasObj.append(
                Reseña(r[0], esPremium, fechaReseña, comentarioRes, tipoReseña, vino)
            )
        return reseñasObj


    def desMaterializarTiposReseña(self):
        tipos = self._DB.getTiposReseña()
        lista_valores = [tipo[0] for tipo in tipos]
        return lista_valores


    def desMaterializarDatosBodega(self, datosB, datosR):
        d = datosB
        region = self.desMaterializarDatosRegion(datosR)
        return Bodega(d[0], [d[1], d[2]], d[3],
                      d[4],d[5],region)


    def desMaterializarDatosRegion(self, datosR):
        r = datosR
        return RegiónVitivinícola(r[0], r[1])


    def desMaterializarRegionesDeProvincia(self, idProv):
        regionesDesmat = self._DB.getRegionesDeProvincia(idProv)
        regionesObj = []
        for r in regionesDesmat:
            regionesObj.append(
                RegiónVitivinícola(r[0], r[1])
            )
        return regionesObj


    def desMaterializarProvinciasDePais(self, idPais):
        provinciasDesmat = self._DB.getProvinciasDePais(idPais)
        provinciasObj = []
        for pr in provinciasDesmat:
            regiones = self.desMaterializarRegionesDeProvincia(pr[0])
            provinciasObj.append(
                Provincia(pr[1], regiones)
            )
        return provinciasObj


    def desMaterializarPaises(self):
        paisesDesmat = self._DB.getPaises()
        paisesObj = []
        for pa in paisesDesmat:
            provincias = self.desMaterializarProvinciasDePais(pa[0])
            paisesObj.append(
                Pais(pa[1], provincias)
            )
        return paisesObj

