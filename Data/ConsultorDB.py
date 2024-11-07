import sqlite3
from Data.ConexionDB import ConexionDB


class ConsultorDB:
    def __init__(self):
        self._DB = ConexionDB()
        self._cursor = self._DB.cursor
        self._conexion = self._DB.conexion


    # Pasar **args, **kwargs para hacerlo genérico?
    def ejecutarConsulta(self, nombreConsulta, consulta):
        col = []
        try:
            with self._conexion:
                self._cursor.execute(consulta)
                while row := self._cursor.fetchone():
                    col.append(row)
        except sqlite3.Error as e:
            print(f"Error consultando {nombreConsulta} en la BD: ", e)
        return col


    def getTiposReseña(self):
        tipos = self.ejecutarConsulta("TiposReseña",
                    '''SELECT
                    TiposReseña.nombre
                    FROM TiposReseña''',
                )
        return tipos


    def getReseñasDeVino(self, idVino:int):
        reseñas = []
        try:
            with self._conexion:
                self._cursor.execute(
                '''SELECT
                Reseñas.puntaje,
                Reseñas.esPremium,
                Reseñas.fecha,
                Reseñas.comentario,
                Reseñas.idTipo
                FROM Reseñas
                WHERE Reseñas.idVino = ?''', (idVino,)
            )
                while row := self._cursor.fetchone():
                        reseñas.append(row)
        except sqlite3.Error as e:
            print("Error consultando las Reseñas en la BD: ", e)
        return reseñas


    def getProvinciasDePais(self, idPais):
        provincias = []
        try:
            with self._conexion:
                self._cursor.execute('''
                SELECT
                Provincias.idProv as idProv,
                Provincias.nombre as nombreProv
                FROM Provincias
                WHERE Provincias.idPais = ?''', (idPais,))
                while row := self._cursor.fetchone():
                        provincias.append(row)
        except sqlite3.Error as e:
            print("Error consultando las Provincias en la BD: ", e)
        return provincias


    def getRegionesDeProvincia(self, idProv):
        regiones = []
        try:
            with self._conexion:
                self._cursor.execute('''
                SELECT
                Regiones.nombre as nombreReg,
                Regiones.descripcion as descReg
                FROM Regiones
                WHERE Regiones.idProv = ?''', (idProv,))
                while row := self._cursor.fetchone():
                        regiones.append(row)
        except sqlite3.Error as e:
            print("Error consultando las Regiones en la BD: ", e)
        return regiones


    def getPaises(self):
        paises = self.ejecutarConsulta("Paises",
                               '''SELECT
                               Paises.idPais as idPais,
                               Paises.nombre as nombrePais
                               FROM Paises'''
                                       )
        return paises 


    def getVinosFull(self):
        vinos = self.ejecutarConsulta("Vinos",
                    '''SELECT
                    Vinos.idVino as idVino,
                    Vinos.nombre as nombreVino,
                    Vinos.varietal as varietalVino,
                    Vinos.precio as precioVino,
                    Vinos.añada as añadaVino,
                    Vinos.fechaActu as fechaActualizacionVino,
                    Vinos.imgEtiqueta as imgEtiquetaVino,
                    Vinos.notaCata as notaCataVino,
                    Bodegas.nombre as nombreBodega,
                    Bodegas.latUbicacion as latUbicacionBodega,
                    Bodegas.longUbicacion as longUbicacionBodega,
                    Bodegas.descripcion as descripcionBodega,
                    Bodegas.historia as historiaBodega,
                    Bodegas.periodoActu as periodoActualizacionBodega,
                    Regiones.nombre as nombreRegion,
                    Regiones.descripcion as descripcionRegion
                    FROM Vinos
                    LEFT JOIN Bodegas ON Vinos.idBod = Bodegas.idBod
                    LEFT JOIN Regiones ON Bodegas.idReg = Regiones.idReg;''')
        return vinos
