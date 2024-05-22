from datetime import datetime
from PyQt6.QtCore import QSize, Qt, QDateTime
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QComboBox, QHBoxLayout, QLabel, QLineEdit, QMainWindow, QMessageBox, QPushButton, QRadioButton, QStyle, QTextEdit, QVBoxLayout, QWidget, QDateEdit

qa = Qt.AlignmentFlag  # Simplemente para escribir menos


class Botones(QWidget):
    def __init__(self):
        super().__init__()
        self._acceptButton = QPushButton("Aceptar")
        self._cancelButton = QPushButton("Cancelar")
        self.construirUI()

    def construirUI(self):
        btnAccept = self._acceptButton
        btnAccept.setEnabled(False)
        btnCancel = self._cancelButton
        btnCancel.clicked.connect(self.cancelar)

        icono_ok = QStyle.StandardPixmap.SP_DialogOkButton
        icono_cancel = QStyle.StandardPixmap.SP_DialogCloseButton
        btnAccept.setIcon(self.style().standardIcon(icono_ok))
        btnCancel.setIcon(self.style().standardIcon(icono_cancel))

        lytBotones = QHBoxLayout()
        lytBotones.addWidget(btnCancel)
        lytBotones.addWidget(btnAccept)

        self.setLayout(lytBotones)

    def cancelar(self):
        dlg = QMessageBox(self)
        dlg.setWindowTitle("¿Confirmar?")
        dlg.setText("¿Está seguro que desea cancelar?")
        dlg.setStandardButtons(
            QMessageBox.StandardButton.No | QMessageBox.StandardButton.Yes
        )
        dlg.setIcon(QMessageBox.Icon.Question)
        button = dlg.exec()

        if button == QMessageBox.StandardButton.Yes:
            parent_window = self.window()
            if isinstance(parent_window, WindowGenReporte):
                parent_window.close()



class Reportes(QWidget):
    def __init__(self, gestor):
        super().__init__()
        self.gestor = gestor
        # Los tipos de reportes en realidad se deberían obtener desde el gestor, y el gestor obtenerlos desde el service
        self._tiposReportes = [
            "Excel", "PDF",
            "TXT", "Mail"
        ]
        self.construirUI()

    def construirUI(self):
        lblTipoReporte = QLabel("Tipo de reporte:")
        self._cmbTipoReporte = QComboBox()

        for tipo in self._tiposReportes:
            self._cmbTipoReporte.addItem(tipo)
        self._cmbTipoReporte.setCurrentIndex(0)
        # self._cmbTipoReseña.currentIndexChanged.connect(self.tomarTipoReseña)
        self._cmbTipoReporte.setDisabled(True)

        lytReporte = QHBoxLayout()
        lytReporte.addWidget(lblTipoReporte)
        lytReporte.addWidget(self._cmbTipoReporte)

        self.setLayout(lytReporte)

    def solicitarTipoReporte(self, toggle):
        self._cmbTipoReporte.setDisabled(not toggle)

    def tomarTipoReporte(self):
        self.gestor.tomarTipoReporte(self._cmbTipoReporte.currentText())


class Reseñas(QWidget):
    def __init__(self, gestor):
        super().__init__()
        self.gestor = gestor
        # Los tipos de reseña en realidad se deberían obtener desde el gestor, y el gestor obtenerlos desde el service
        self._tiposReseñas = [
            "Tipo 1", "Tipo 2",
            "Tipo 3", "Tipo 4"
        ]
        self.construirUI()

    def construirUI(self):
        lblTipoReseña = QLabel("Tipo de reseña:")
        self._cmbTipoReseña = QComboBox()

        for tipo in self._tiposReseñas:
            self._cmbTipoReseña.addItem(tipo)
        # Segfaults for some reason wtf
        # self._cmbTipoReseña.currentIndexChanged.connect(self.tomarTipoReseña)
        self._cmbTipoReseña.setCurrentIndex(0)
        self._cmbTipoReseña.setDisabled(True)

        lytReseña = QHBoxLayout()
        lytReseña.addWidget(lblTipoReseña)
        lytReseña.addWidget(self._cmbTipoReseña)

        self.setLayout(lytReseña)

    def solicitarTipoReseña(self, toggle):
        self._cmbTipoReseña.setDisabled(not toggle)

    def tomarTipoReseña(self):
        self.gestor.tomarTipoReseña(self._cmbTipoReseña.currentText())


class Fechas(QWidget):
    def __init__(self, gestor):
        super().__init__()
        self._fechaDesde = QDateEdit()
        self._fechaHasta = QDateEdit()
        self.gestor = gestor
        self.construirUI()

    def construirUI(self):
        self._msgValidaciónFechasLbl = QLabel()

        datepickers = [self._fechaDesde, self._fechaHasta]
        for d in datepickers:
            d.dateChanged.connect(self.tomarFechaDesdeYHasta)
            d.setDateTime(QDateTime.currentDateTime())
            d.setCalendarPopup(True)
            d.setAlignment(qa.AlignLeft | qa.AlignTop)

        lblFechaDesde = QLabel("Fecha Desde: ")
        lblFechaHasta = QLabel("Fecha Hasta: ")
        labels = [lblFechaDesde, lblFechaHasta, self._msgValidaciónFechasLbl]
        for l in labels:
            l.setAlignment(qa.AlignLeft | qa.AlignTop)

        lytFechaDesde = QHBoxLayout()
        lytFechaHasta = QHBoxLayout()
        layouts = [lytFechaDesde, lytFechaHasta]
        lytFechas = QVBoxLayout()  # Layout final que contiene a los 2 anteriores
        lytFechas.addWidget(self._msgValidaciónFechasLbl)
        for i in range(len(layouts)):
            layouts[i].addWidget(labels[i])
            layouts[i].addWidget(datepickers[i])
            lytFechas.addLayout(layouts[i])

        lytFechas.setSpacing(25)
        self.setLayout(lytFechas)

    def tomarFechaDesdeYHasta(self):
        fechaDesde = self._fechaDesde.date().toPyDate()
        fechaHasta = self._fechaHasta.date().toPyDate()
        sonValidas = self.gestor.tomarFechaDesdeYHasta(fechaDesde, fechaHasta)
        if sonValidas:
            self._msgValidaciónFechasLbl.setText(
                "El rango de fechas seleccionado es válido")

        else:
            self._msgValidaciónFechasLbl.setText(
                "La fecha desde no puede ser mayor que la fecha hasta")
        return sonValidas


class WindowGenReporte(QMainWindow):
    def __init__(self):
        # When you subclass a Qt class you must always call the
        # super __init__ function to allow Qt to set up the object.
        super().__init__()
        self.setWindowTitle("Generar Reporte Ranking Vinos")
        self.setFixedSize(600, 480)

    def solicitarFechaDesdeYHasta(self, gestor):
        self.gestor = gestor
        self.construirUI()

    def construirUI(self):
        # Labels
        lblTitle = QLabel("Generar Reporte Ranking Vinos")
        lblTitle.setAlignment(qa.AlignLeft)
        # self._frameReportes = Reportes(self.gestor)
        self._frameBotones = Botones()
        self._frameReportes = Reportes(self.gestor)
        self._frameReseñas = Reseñas(self.gestor)
        self._frameFechas = Fechas(self.gestor)

        # Layout design
        self._lytMain = QVBoxLayout()

        # self.frameFechas = Fechas(self.gestor)
        # self.frameReseñas = Reseñas(self.gestor)
        # accept_cancel_btns = AcceptCancelButtons()

        # Add to the main layout in order of appearance
        self._lytMain.addWidget(lblTitle)
        self._lytMain.addWidget(self._frameFechas)
        self._lytMain.addWidget(self._frameReseñas)
        self._lytMain.addWidget(self._frameReportes)
        self._lytMain.addWidget(self._frameBotones)

        # Set the window's layout
        container = QWidget()
        container.setLayout(self._lytMain)

        # Set the central widget of the Window.
        self.setCentralWidget(container)

    def solicitarTipoReseña(self, toggleCombo):
        self._frameReseñas.solicitarTipoReseña(toggleCombo)

    def solicitarTipoReporte(self, toggleCombo):
        self._frameReportes.solicitarTipoReporte(toggleCombo)
