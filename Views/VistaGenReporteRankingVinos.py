from datetime import datetime
from PyQt6.QtCore import QSize, Qt, QDateTime
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QComboBox, QHBoxLayout, QLabel, QLineEdit, QMainWindow, QMessageBox, QPushButton, QRadioButton, QStyle, QTextEdit, QVBoxLayout, QWidget, QDateEdit

from Controllers.GestorGenReporteRankingVinos import GestorGenReporteRankingVinos


qa = Qt.AlignmentFlag # Simplemente para escribir menos
gestor = GestorGenReporteRankingVinos()

class Reseñas(QWidget):
    def __init__(self):
        super().__init__()
        # Los tipos de reseña en realidad se deberían obtener desde el gestor, y el gestor obtenerlos desde el service
        self._tipos_reseñas = [
            "Tipo 1", "Tipo 2",
            "Tipo 3", "Tipo 4"
        ]

    def construirUI(self):
        tipoReseñaLbl = QLabel("Tipo de reseña:").setAlignment(qa.AlignLeft | qa.AlignTop)
        self._tipoReseñaCmb = QComboBox()

        for tipo in self._tipos_reseñas:
            self._tipoReseñaCmb.addItem(tipo)

        self._tipoReseñaCmb.setDisabled(True)

    def solicitarTipoReseña(self):
        self._tipoReseñaCmb.setDisabled(False)





class Fechas(QWidget):
    def __init__(self):
        super().__init__()
        self._fechaDesde = QDateEdit()
        self._fechaHasta = QDateEdit()
        self.construirUI()

    def construirUI(self):
        self._msgValidaciónFechasLbl = QLabel()

        datepickers = [self._fechaDesde, self._fechaHasta]
        for d in datepickers:
            d.dateChanged.connect(self.tomarFechaDesdeYHasta)
            d.setDateTime(QDateTime.currentDateTime())
            d.setCalendarPopup(True)
            d.setAlignment(qa.AlignLeft | qa.AlignTop)

        fechaDesdeLbl = QLabel("Fecha Desde: ")
        fechaHastaLbl = QLabel("Fecha Hasta: ")
        labels = [fechaDesdeLbl, fechaHastaLbl, self._msgValidaciónFechasLbl]
        for l in labels:
            l.setAlignment(qa.AlignLeft | qa.AlignTop)

        fechaDesdeLayout = QHBoxLayout()
        fechaHastaLayout = QHBoxLayout()
        layouts = [fechaDesdeLayout, fechaHastaLayout]
        fechasLayout = QVBoxLayout() # Layout final que contiene a los 2 anteriores
        fechasLayout.addWidget(self._msgValidaciónFechasLbl)
        for i in range(len(layouts)):
            layouts[i].addWidget(labels[i])
            layouts[i].addWidget(datepickers[i])
            fechasLayout.addLayout(layouts[i])

        fechasLayout.setSpacing(25)
        self.setLayout(fechasLayout)

    def tomarFechaDesdeYHasta(self):
        fechaDesde = self._fechaDesde.date().toPyDate()
        fechaHasta = self._fechaHasta.date().toPyDate()
        if gestor.tomarFechaDesdeYHasta(fechaDesde, fechaHasta):
            self._msgValidaciónFechasLbl.setText("El rango de fechas seleccionado es válido")
        else:
            self._msgValidaciónFechasLbl.setText("La fecha desde no puede ser mayor que la fecha hasta")


class WindowGenReporte(QMainWindow):
    def __init__(self):
        # When you subclass a Qt class you must always call the 
        # super __init__ function to allow Qt to set up the object.
        super().__init__()
        self.setWindowTitle("Generar Reporte Ranking Vinos")
        self.construirUI()

    def construirUI(self):
        # Labels
        titleLbl = QLabel("Generar Reporte Ranking Vinos")
        titleLbl.setAlignment(qa.AlignLeft)

        # Layout design
        mainLayout = QVBoxLayout()

        self.fechasFrame = Fechas()
        self.reseñasFrame = Reseñas()
        # accept_cancel_btns = AcceptCancelButtons()

        # Add to the main layout in order of appearance
        mainLayout.addWidget(titleLbl)
        mainLayout.addWidget(self.fechasFrame)
        mainLayout.addWidget(self.reseñasFrame)
        # main_layout.addWidget(accept_cancel_btns)

        # Set the window's layout
        container = QWidget()
        container.setLayout(mainLayout)

        # Set the central widget of the Window.
        self.setCentralWidget(container)

    def solicitarFechaDesdeYHasta(self):
        pass

    def solicitarTipoReseña(self):
        self.reseñasFrame.solicitarTipoReseña()
