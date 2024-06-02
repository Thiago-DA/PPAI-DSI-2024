#!/usr/bin/env python

import sys
from Views.VistaPrincipal import VentanaPrincipal
from PyQt6.QtWidgets import QApplication

if __name__ == "__main__":

    app = QApplication([])

    window = VentanaPrincipal()
    window.show()  # habilitarPantalla()

    # Iniciar el loop que gestiona los eventos y señales.
    sys.exit(app.exec())
