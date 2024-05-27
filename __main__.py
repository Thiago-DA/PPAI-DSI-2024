#!/usr/bin/env python

import sys
from Controllers.GestorGenReporteRankingVinos import GestorGenReporteRankingVinos
from Services.reseñaService import ReseñaService
from Services.vinosService import VinoService
from Services.paisService import PaisService
from Views.VistaGenReporteRankingVinos import WindowGenReporte
from PyQt6.QtWidgets import QApplication

if __name__ == "__main__":
    paises = PaisService().crearPaises()
    vinos = VinoService().crearVinos()
    tiposReseña = ReseñaService().getTiposReseña()

    app = QApplication([])

    gestor = GestorGenReporteRankingVinos
    window = WindowGenReporte()
    window.show()  # habilitarPantalla()
    GestorGenReporteRankingVinos(window, tiposReseña, paises, vinos).generarRankingVinos()

    # Iniciar el loop que gestiona los eventos y señales.
    sys.exit(app.exec())
