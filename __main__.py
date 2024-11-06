#!/usr/bin/env python

import sys
from Views.VistaPrincipal import VentanaPrincipal
from Data.ConexionDB import ConexionDB
from PyQt6.QtWidgets import QApplication

if __name__ == "__main__":
    conexionDB = ConexionDB()
    try:
        conexionDB.crearDB()
    except:
        # Si ya está creada, no hacer nada
        pass

    app = QApplication([])

    window = VentanaPrincipal()
    window.show()  # habilitarPantalla()

    # Iniciar el loop que gestiona los eventos y señales.
    sys.exit(app.exec())
