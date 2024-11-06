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


    # def genericCheck(self, col, callable):
    #     if col is not None:
    #         reseñasDesmat = col 
    #     elif self._DB is not None:
    #         reseñasDesmat = callable
    #     else:
    #         print("No se pudo establecer conexión a la BD.")
    #         return

    def materializarVinos(self, vinos=None):
        if vinos is not None:
            vinosDesmat = vinos
        elif self._DB is not None:
            vinosDesmat = self._DB.getVinos()
        else:
            print("No se pudo establecer conexión a la BD.")
            return

        vinosObj=[]
        for v in vinosDesmat:
            reseñas = self.materializarReseñas(v[7])
            bodegasDesmat = v[8]
            vinosObj.append(
                Vino(v[0], v[1], v[2], v[3], v[4],
                     v[5],v[6], reseñas, Bodega)
            )
        return vinosObj

    def materializarReseñas(self, reseñas=None):
        if reseñas is not None:
            reseñasDesmat = reseñas
        elif self._DB is not None:
            reseñasDesmat = self._DB.getReseñas()
        else:
            print("No se pudo establecer conexión a la BD.")
            return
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
        print("SI SE EJECUTO ESTO")
        tipos = self._DB.getTiposReseña()
        lista_valores = [tipo[0] for tipo in tipos]
        return lista_valores

    def materializarBodegas(self, bodegas=None):
        if bodegas is not None:
            bodegasDesmat = bodegas
        elif self._DB is not None:
            bodegasDesmat = self._DB.getBodegas()
        else:
            print("No se pudo establecer conexión a la BD.")
            return
        reseñasObj = []
