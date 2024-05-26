#!/usr/bin/env python

import sys
from Controllers.GestorGenReporteRankingVinos import GestorGenReporteRankingVinos
from Services.vinosService import VinoService
from Views.VistaGenReporteRankingVinos import WindowGenReporte
from PyQt6.QtWidgets import QApplication

if __name__ == "__main__":
    vinos = VinoService().crearVinos()

    app = QApplication([])

    gestor = GestorGenReporteRankingVinos
    window = WindowGenReporte()
    window.show()  # habilitarPantalla()
    GestorGenReporteRankingVinos(window, vinos).generarRankingVinos()

    # Iniciar el loop que gestiona los eventos y señales.
    sys.exit(app.exec())
