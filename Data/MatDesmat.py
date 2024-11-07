from Data.ConexionDB import ConexionDB
from Models.Vino import Vino
from Models.Reseña import Reseña
from Models.Bodega import Bodega
from Models.Pais import Pais
from Models.Provincia import Provincia
from Models.RegiónVitivinícola import RegiónVitivinícola
from datetime import datetime, date


class MatDesmat:
    def __init__(self):
        self._DB = ConexionDB()


    def materializarVinos(self):
        vinosDesmat = self._DB.getVinosFull()
        vinosObj=[]
        for v in vinosDesmat:
            reseñas = self.materializarReseñasDeVino(v[0])
            datosRegion = [v[14], v[15]]
            datosBodega = [v[8], v[9], v[10], v[11], v[12], v[13]]
            bodega = self.materializarDatosBodega(datosBodega, datosRegion)
            vinosObj.append(
                Vino(v[1], v[2], v[3], v[4], v[5],
                     v[6],v[7], reseñas, bodega)
            )
        return vinosObj


    def materializarReseñasDeVino(self, idVino):
        reseñasDesmat = self._DB.getReseñasDeVino(idVino)
        reseñasObj = []
        for r in reseñasDesmat:

            esPremium = False
            if r[1] == 1:
                esPremium = True

            fechaReseña = datetime.strptime(r[2], "%Y-%m-%d").date()

            # La lista tiene índices de 0 a 2, pero en la BD cada
            # tipo está asociado a un número de 1 a 3, por eso restamos 1
            tipoReseña = self.materializarTiposReseña()[r[4] - 1]
            reseñasObj.append(
                Reseña(r[0], esPremium, fechaReseña, r[3], tipoReseña)
            )
        return reseñasObj


    def materializarTiposReseña(self):
        tipos = self._DB.getTiposReseña()
        lista_valores = [tipo[0] for tipo in tipos]
        return lista_valores


    def materializarDatosBodega(self, datosB, datosR):
        d = datosB
        region = self.materializarDatosRegion(datosR)
        return Bodega(d[0], [d[1], d[2]], d[3],
                      d[4],d[5],region)

    # def materializarDatosProvincia(self, datosPr):
    #     d = datosPr
    #     regionesDesmat = 

    def materializarDatosRegion(self, datosR):
        r = datosR
        return RegiónVitivinícola(r[0], r[1])

    def materializarRegionesDeProvincia(self, idProv):
        regionesDesmat = self._DB.getRegionesDeProvincia(idProv)
        regionesObj = []
        for r in regionesDesmat:
            regionesObj.append(
                RegiónVitivinícola(r[0], r[1])
            )
        return regionesObj

    def materializarProvinciasDePais(self, idPais):
        provinciasDesmat = self._DB.getProvinciasDePais(idPais)
        provinciasObj = []
        for pr in provinciasDesmat:
            regiones = self.materializarRegionesDeProvincia(pr[0])
            provinciasObj.append(
                Provincia(pr[1], regiones)
            )
        return provinciasObj


    def materializarPaises(self):
        paisesDesmat = self._DB.getPaises()
        paisesObj = []
        for pa in paisesDesmat:
            provincias = self.materializarProvinciasDePais(pa[0])
            paisesObj.append(
                Pais(pa[1], provincias)
            )
        print(paisesObj)
        return paisesObj


        # Pais(nombre, provinciasPais)

        # for r in regionesDesmat:
        #     nombreReg = r[0],
        #     descReg = r[1],
        #     provReg = r[2],
        #     Pais(r[3], )
