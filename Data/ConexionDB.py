import sqlite3
import os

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



