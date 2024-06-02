#!/usr/bin/env python

import sys
from Views.VistaGenReporteRankingVinos import WindowGenReporte
from PyQt6.QtWidgets import QApplication

if __name__ == "__main__":

    app = QApplication([])

    window = WindowGenReporte()
    window.show()  # habilitarPantalla()

    # Iniciar el loop que gestiona los eventos y señales.
    sys.exit(app.exec())
