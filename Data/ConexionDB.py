import sqlite3
import os
from datetime import datetime
from Services.bodegaService import BodegaService
from Services.reseñaService import ReseñaService
from Services.vinosService import VinoService
from Services.paisService import PaisService

class ConexionDB:
    _instance = None
    _conexion = None
    _cursor = None

    # Asegurarse de que haya solo una instancia de conexion
    def __new__(cls):
        if type(cls._instance) != cls:
            cls._instance = super(ConexionDB, cls).__new__(cls)
            try:
                db_path = os.path.join('Data', 'Datos.db')
                cls._instance._conexion = sqlite3.connect(db_path)
                cls._instance._cursor = cls._instance._conexion.cursor()
            except sqlite3.Error as e:
                print("Error al intentar establecer conexión con la BD: ", e)
        return cls._instance
    

    @property
    def conexion(self):
        return self._conexion  
    
    @property
    def cursor(self):
        return self._cursor


    def crearTablas(self):
        self.cursor.execute('''CREATE TABLE TiposReseña(
                                    idTipo INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                                    nombre TEXT NOT NULL)'''
                            )
        self.cursor.execute('''CREATE TABLE Paises(
                                    idPais INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                                    nombre TEXT NOT NULL)'''
                            )
        self.cursor.execute('''CREATE TABLE Provincias(
                                    idProv INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                                    nombre TEXT NOT NULL,
                                    idPais INTEGER NOT NULL,
                                    FOREIGN KEY(idPais) REFERENCES Paises(idPais))'''
                            )
        self.cursor.execute('''CREATE TABLE Regiones(
                                    idReg INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                                    nombre TEXT NOT NULL,
                                    descripcion TEXT NOT NULL,
                                    idProv INTEGER NOT NULL,
                                    FOREIGN KEY(idProv) REFERENCES Provincias(idProv))'''
                            )
        self.cursor.execute('''CREATE TABLE Bodegas(
                                    idBod INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                                    nombre TEXT NOT NULL,
                                    latUbicacion REAL NOT NULL,
                                    longUbicacion REAL NOT NULL,
                                    descripcion TEXT NOT NULL,
                                    historia TEXT NOT NULL,
                                    periodoActu TEXT NOT NULL,
                                    idReg INTEGER NOT NULL,
                                    FOREIGN KEY(idReg) REFERENCES Regiones(idReg))'''
                            )
        self.cursor.execute('''CREATE TABLE Vinos(
                                    idVino INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                                    nombre TEXT NOT NULL,
                                    varietal TEXT NOT NULL,
                                    precio INTEGER NOT NULL,
                                    añada INTEGER NOT NULL,
                                    fechaActu TEXT NOT NULL,
                                    imgEtiqueta TEXT NOT NULL,
                                    notaCata TEXT NOT NULL,
                                    idBod INTEGER NOT NULL,
                                    FOREIGN KEY(idBod) REFERENCES Bodegas(idBod))'''
                            )
        self.cursor.execute('''CREATE TABLE Reseñas(
                                    idRes INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                                    puntaje REAL NOT NULL,
                                    esPremium INTEGER NOT NULL,
                                    fecha TEXT NOT NULL,
                                    comentario TEXT NOT NULL,
                                    idTipo INTEGER NOT NULL,
                                    idVino INTEGER NOT NULL,
                                    FOREIGN KEY(idTipo) REFERENCES TiposReseña(idTipo),
                                    FOREIGN KEY(idVino) REFERENCES Vinos(idVino))'''
                            )


    def llenarTiposReseña(self, tiposReseña):
        for tipo in tiposReseña:
            self.cursor.execute(
                '''INSERT INTO TiposReseña (nombre) VALUES(?)''',
                (tipo,)
            )


    def insertarPais(self, pais):
        self.cursor.execute(
            '''INSERT INTO Paises(nombre) values(?)''',
            (pais.nombre,)
        )
        return self.cursor.lastrowid


    def insertarProvincia(self, provincia, idPais):
        self.cursor.execute(
            '''INSERT INTO Provincias(
                    nombre,
                    idPais) values(?,?)''',
            (provincia.nombre, idPais)
        )
        return self.cursor.lastrowid


    def insertarRegion(self, region, idProvincia):
        self.cursor.execute(
            '''INSERT INTO Regiones(
                    nombre,
                    descripcion,
                    idProv) values(?,?,?)''',
            (region.nombre, region.descripción, idProvincia)
        )
        return self.cursor.lastrowid


    def insertarBodega(self, bodega, idRegion):
        self.cursor.execute(
            '''INSERT INTO Bodegas(
                    nombre,
                    latUbicacion,
                    longUbicacion,
                    descripcion,
                    historia,
                    periodoActu,
                    idReg) values(?, ?, ?, ?, ?, ?, ?)''',
            (bodega.nombre, bodega.coordenadasUbicación[0],
             bodega.coordenadasUbicación[1],
             bodega.descripción, bodega.historia,
             bodega.periodoActualización, idRegion)
        )
        return self.cursor.lastrowid


    def insertarVino(self, vino, idBodega):
        self.cursor.execute(
            '''INSERT INTO Vinos (nombre,
                                varietal,
                                precio,
                                añada,
                                fechaActu,
                                imgEtiqueta,
                                notaCata,
                                idBod) values(?,?,?,?,?,?,?,?)''',
            (vino.nombre, vino.varietal, vino.precioARS,
             vino.añada, vino.fechaActualización,
             vino.imagenEtiqueta, vino.notaDeCataBodega, idBodega)
        )
        return self.cursor.lastrowid


    def insertarReseña(self, reseña, idVino, idTipo):
        self.cursor.execute(
            '''INSERT INTO Reseñas(
                    puntaje,
                    esPremium,
                    fecha,
                    comentario,
                    idTipo,
                    idVino) values(?,?,?,?,?,?)''',
            (reseña.puntaje, reseña.esPremium, reseña.fechaReseña.strftime('%Y-%m-%d'),
             reseña.comentario, idTipo, idVino)
        )
        return self.cursor.lastrowid


    def crearDB(self):
        assert self.cursor is not None
        paises = PaisService().crearPaises()
        vinos = VinoService().crearVinos()
        bodegas = BodegaService().obtenerBodegas()
        tiposReseña = ReseñaService().getTiposReseña()

        with self.conexion:
            self.crearTablas()
            self.llenarTiposReseña(tiposReseña)

            for pais in paises:
                idPais = self.insertarPais(pais)
                for provincia in pais.provincias:
                    idProvincia = self.insertarProvincia(provincia, idPais)
                    for region in provincia.regiones:
                        idRegion = self.insertarRegion(region, idProvincia)
                        for bodega in bodegas:
                            if region.nombre == bodega.getRegiónBodega():
                                idBodega = self.insertarBodega(bodega, idRegion)
                                for vino in vinos:
                                    if bodega.nombre == vino.getNombreBodega():
                                        idVino = self.insertarVino(vino, idBodega)
                                        for reseña in vino.reseñas:
                                            if reseña.tipoReseña == tiposReseña[0]:
                                                idTipo = 1
                                            elif reseña.tipoReseña == tiposReseña[1]:
                                                idTipo = 2
                                            else:
                                                idTipo = 3
                                            self.insertarReseña(reseña, idVino, idTipo)
        self.conexion.commit()

    def getTiposReseña(self):
        tipos = []
        try:
            with self.conexion:
                self.cursor.execute(
                    '''SELECT
                    TiposReseña.nombre
                    FROM TiposReseña'''
                )
                while row := self.cursor.fetchone():
                        tipos.append(row)
        except sqlite3.Error as e:
            print("Error consultando los Tipos en la BD: ", e)
        return tipos


    def getReseñasDeVino(self, idVino:int):
        reseñas = []
        try:
            with self.conexion:
                self.cursor.execute(
                '''SELECT
                Reseñas.puntaje,
                Reseñas.esPremium,
                Reseñas.fecha,
                Reseñas.comentario,
                Reseñas.idTipo
                FROM Reseñas
                WHERE Reseñas.idVino = ?''', (idVino,)
            )
                while row := self.cursor.fetchone():
                        reseñas.append(row)
        except sqlite3.Error as e:
            print("Error consultando las Reseñas en la BD: ", e)
        return reseñas

    def getProvinciasDePais(self, idPais):
        provincias = []
        try:
            with self.conexion:
                self.cursor.execute('''
                SELECT
                Provincias.idProv as idProv,
                Provincias.nombre as nombreProv
                FROM Provincias
                WHERE Provincias.idPais = ?''', (idPais,))
                while row := self.cursor.fetchone():
                        provincias.append(row)
        except sqlite3.Error as e:
            print("Error consultando las Provincias en la BD: ", e)
        return provincias

    def getRegionesDeProvincia(self, idProv):
        regiones = []
        try:
            with self.conexion:
                self.cursor.execute('''
                SELECT
                Regiones.nombre as nombreReg,
                Regiones.descripcion as descReg
                FROM Regiones
                WHERE Regiones.idProv = ?''', (idProv,))
                while row := self.cursor.fetchone():
                        regiones.append(row)
        except sqlite3.Error as e:
            print("Error consultando las Regiones en la BD: ", e)
        return regiones

    def getPaises(self):
        paises = []
        try:
            with self.conexion:
                self.cursor.execute('''
                SELECT
                Paises.idPais as idPais,
                Paises.nombre as nombrePais
                FROM Paises''')
                while row := self.cursor.fetchone():
                        paises.append(row)
        except sqlite3.Error as e:
            print("Error consultando los Paises en la BD: ", e)
        return paises 

    def getRegionesFull(self):
        regiones = []
        try:
            with self.conexion:
                self.cursor.execute(
                '''SELECT
                Regiones.nombre as nombreReg,
                Regiones.descripcion as descReg,
                Provincias.nombre as nombreProv,
                Paises.nombre as nombrePais
                FROM Regiones
                LEFT JOIN Provincias ON Regiones.idProv = Provincias.idProv
                LEFT JOIN Paises ON Provincias.idPais = Paises.idPais;'''
            )
                while row := self.cursor.fetchone():
                        regiones.append(row)
        except sqlite3.Error as e:
            print("Error consultando los Paises en la BD: ", e)

    def getVinosFull(self):
        vinos = []
        try:
            with self.conexion:
                self.cursor.execute(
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
                while row := self.cursor.fetchone():
                        vinos.append(row)
        except sqlite3.Error as e:
            print("Error consultando los Vinos en la BD: ", e)
        return vinos

