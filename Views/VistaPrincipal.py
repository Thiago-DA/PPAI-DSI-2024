from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QMainWindow, QPushButton, QVBoxLayout, QWidget
from Views.VistaGenReporteRankingVinos import WindowGenReporte


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Administración de BonVino")
        self.setFixedSize(1200, 600)
        self.construirUI()

    def construirUI(self):
        # Fondo
        imagenFondo = QPixmap("Resources/portada_bonvino.png")
        imagenFondo = imagenFondo.scaledToWidth(self.width())
        fondo = QLabel()
        fondo.setPixmap(imagenFondo)
        # Botones
        btnGenReporte = QPushButton("Generar reporte vinos")
        btnGenReporte.setFixedHeight(200)
        btnGenReporte.clicked.connect(self.generarReporte)
        btnSalir = QPushButton("Salir")
        btnSalir.setFixedHeight(200)
        btnSalir.clicked.connect(self.salir)
        botonesVerticales = QVBoxLayout()
        botonesVerticales.addWidget(btnGenReporte)
        botonesVerticales.addWidget(btnSalir)
        # Juntar todo
        self._lytMain = QHBoxLayout()
        self._lytMain.addWidget(fondo)
        self._lytMain.addLayout(botonesVerticales)
        container = QWidget()
        container.setLayout(self._lytMain)
        self.setCentralWidget(container)

    def generarReporte(self):
        ventanaReporte = WindowGenReporte(self)
        ventanaReporte.show()
        self.hide()

    def salir(self):
        exit(0)

    # Override el método de QMainWindow que se encarga de cerrar la ventana
    # Por alguna razón sin el override se vuelve a abrir sola
    def closeEvent(self, a0):
        if a0 is not None:
            a0.accept()
            exit(0)
