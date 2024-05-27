from PyQt6.QtCore import Qt, QDateTime
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QComboBox, QHBoxLayout, QLabel, QMainWindow, QMessageBox, QPushButton, QStyle, QVBoxLayout, QWidget, QDateEdit

qa = Qt.AlignmentFlag  # Simplemente para escribir menos

class WindowGenReporte(QMainWindow):
    def __init__(self):
        # When you subclass a Qt class you must always call the
        # super __init__ function to allow Qt to set up the object.
        super().__init__()
        self.setWindowTitle("Generar Reporte Ranking Vinos")
        self.setFixedSize(600, 480)
        self._gestor = None
        self.construirUI()

    def solicitarFechaDesdeYHasta(self, gestor):
        self._gestor = gestor
        self._frameFechas.solicitarFechaDesdeYHasta(self._gestor)

    def construirUI(self):
        # Labels
        lblTitle = QLabel("Generar Reporte Ranking Vinos")
        lblTitle.setAlignment(qa.AlignLeft)
        self._frameBotones = Botones()
        self._frameReportes = Reportes()
        self._frameReseñas = Reseñas()
        self._frameFechas = Fechas()

        # Layout design
        self._lytMain = QVBoxLayout()

        # Add to the main layout in order of appearance
        self._lytMain.addWidget(lblTitle)
        self._lytMain.addWidget(self._frameFechas)
        self._lytMain.addWidget(self._frameReseñas)
        self._lytMain.addWidget(self._frameReportes)
        self._lytMain.addWidget(self._frameBotones)

        # Set the window's layout
        container = QWidget()
        container.setLayout(self._lytMain)

        # Make tab go to the accept button first
        self.setTabOrder(self._frameBotones._acceptButton, self._frameBotones._cancelButton)
        # Set the central widget of the Window.
        self.setCentralWidget(container)

    def solicitarTipoReseña(self, toggleCombo, tipos):
        self._frameReseñas.solicitarTipoResenia(toggleCombo, self._gestor, tipos)

    def mostrarYSolicitarTiposReporte(self, toggleCombo):
        self._frameReportes.mostrarYSolicitarTiposReporte(toggleCombo, self._gestor)

    def solicitarConfirmaciónGenReporte(self, toggleAceptar):
        self._frameBotones.toggleAceptar(toggleAceptar, self._gestor)

    def informarNoHayReseñasPremium(self):
        pass

    def informarGeneraciónExitosa(self, fueExitosa, msgPersonalizado=""):
        dlg = QMessageBox(self)
        dlg.setWindowTitle("Generación de Reporte")
        if fueExitosa:
            dlg.setText("El reporte fue generado con éxito")
            dlg.setIcon(QMessageBox.Icon.Information)
        else:
            dlg.setText("Ocurrió un error al generar el reporte")
            if msgPersonalizado != "":
                dlg.setText(msgPersonalizado)
            dlg.setIcon(QMessageBox.Icon.Warning)
        dlg.setStandardButtons(QMessageBox.StandardButton.Ok)
        button = dlg.exec()

        if button == QMessageBox.StandardButton.Ok:
            dlg.close()


class Botones(QWidget):
    def __init__(self):
        super().__init__()
        self._acceptButton = QPushButton("Aceptar")
        self._cancelButton = QPushButton("Cancelar")
        self._gestor = None
        self.construirUI()

    def construirUI(self):
        btnAccept = self._acceptButton
        btnAccept.clicked.connect(self.aceptar)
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

    def toggleAceptar(self, toggle, gestor):
        self._gestor = gestor
        self._acceptButton.setEnabled(toggle)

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

    def aceptar(self):
        if self._gestor is not None:
            self._gestor.tomarConfirmaciónGenReporte()


class Reportes(QWidget):
    def __init__(self):
        super().__init__()
        self._tiposReportes = [ "Excel", "PDF", "Pantalla" ]
        self._gestor = None
        self._ultimoIndex = -1
        self.construirUI()

    def construirUI(self):
        self._lblTipoReporte = QLabel("Tipo de reporte:")
        self._lblTipoReporte.setVisible(False)
        self._cmbTipoReporte = QComboBox()

        for tipo in self._tiposReportes:
            self._cmbTipoReporte.addItem(tipo)
        self._cmbTipoReporte.currentIndexChanged.connect(self.tomarTipoReporte)
        self._cmbTipoReporte.setVisible(False)
        self._cmbTipoReporte.setDisabled(True)

        lytReporte = QHBoxLayout()
        lytReporte.addWidget(self._lblTipoReporte)
        lytReporte.addWidget(self._cmbTipoReporte)

        self.setLayout(lytReporte)

    def mostrarYSolicitarTiposReporte(self, toggle, gestor):
        self._gestor = gestor
        self._lblTipoReporte.setVisible(toggle)
        self._cmbTipoReporte.setVisible(toggle)
        self._cmbTipoReporte.setDisabled(not toggle)
        self._cmbTipoReporte.setCurrentIndex(self._ultimoIndex)
        if not toggle:
            self._cmbTipoReporte.setCurrentIndex(-1)
            self._gestor.tomarTipoReporte(None)

    def tomarTipoReporte(self):
        tipo = self._cmbTipoReporte.currentText()
        if self._cmbTipoReporte.currentIndex() != -1:
            self._ultimoIndex = self._cmbTipoReporte.currentIndex()
        if tipo != "" or tipo != None:
            if self._gestor is not None:
                self._gestor.tomarTipoReporte(tipo)


class Reseñas(QWidget):
    def __init__(self):
        super().__init__()
        # Los tipos de reseña en realidad se deberían obtener desde el gestor, y el gestor obtenerlos desde el service
        self._tiposResenias = [] 
        self._gestor = None
        self._ultimoIndex = -1
        self.construirUI()

    def construirUI(self):
        self._lblTipoReseña = QLabel("Tipo de reseña:")
        self._lblTipoReseña.setVisible(False)
        self._cmbTipoResenia = QComboBox()

        self._cmbTipoResenia.currentIndexChanged.connect(self.tomarTipoResenia)

        lytReseña = QHBoxLayout()
        lytReseña.addWidget(self._lblTipoReseña)
        lytReseña.addWidget(self._cmbTipoResenia)

        self.setLayout(lytReseña)

    def solicitarTipoResenia(self, toggle, gestor, tiposReseña):
        self._gestor = gestor
        # Cargar el combo
        if self._tiposResenias == []:
            self._tiposResenias = tiposReseña
            for tipo in self._tiposResenias:
                self._cmbTipoResenia.addItem(tipo)

        self._lblTipoReseña.setVisible(toggle)
        self._cmbTipoResenia.setVisible(toggle)
        self._cmbTipoResenia.setDisabled(not toggle)
        self._cmbTipoResenia.setCurrentIndex(self._ultimoIndex)
        if not toggle:
            self._cmbTipoResenia.setCurrentIndex(-1)
            self._gestor.tomarTipoReseña(None)

    def tomarTipoResenia(self):
        tipo = self._cmbTipoResenia.currentText()
        if self._cmbTipoResenia.currentIndex() != -1:
            self._ultimoIndex = self._cmbTipoResenia.currentIndex()
        if tipo != "" or tipo != None:
            if self._gestor is not None: 
                self._gestor.tomarTipoReseña(tipo)


class Fechas(QWidget):
    def __init__(self):
        super().__init__()
        self._fechaDesde = QDateEdit()
        self._fechaHasta = QDateEdit()
        self._gestor = None
        self.construirUI()

    def construirUI(self):
        self._lblValidacionFechas = QLabel()

        datepickers = [self._fechaDesde, self._fechaHasta]
        for d in datepickers:
            d.dateChanged.connect(self.tomarFechaDesdeYHasta)
            d.setCalendarPopup(True)
            d.setAlignment(qa.AlignLeft | qa.AlignTop)
            d.setVisible(False)

        self._lblFechaDesde = QLabel("Fecha Desde: ")
        self._lblFechaHasta = QLabel("Fecha Hasta: ")
        labels = [self._lblFechaDesde, self._lblFechaHasta, self._lblValidacionFechas]
        for l in labels:
            l.setAlignment(qa.AlignLeft | qa.AlignTop)
            l.setVisible(False)

        lytFechaDesde = QHBoxLayout()
        lytFechaHasta = QHBoxLayout()
        layouts = [lytFechaDesde, lytFechaHasta]
        lytFechas = QVBoxLayout()  # Layout final que contiene a los 2 anteriores
        lytFechas.addWidget(self._lblValidacionFechas)
        for i in range(len(layouts)):
            layouts[i].addWidget(labels[i])
            layouts[i].addWidget(datepickers[i])
            lytFechas.addLayout(layouts[i])

        lytFechas.setSpacing(25)
        self.setLayout(lytFechas)

    def solicitarFechaDesdeYHasta(self, gestor):
        self._gestor = gestor
        self._fechaDesde.setVisible(True)
        self._fechaDesde.setDateTime(QDateTime.currentDateTime())
        self._fechaHasta.setVisible(True)
        self._fechaHasta.setDateTime(QDateTime.currentDateTime())
        self._lblFechaDesde.setVisible(True)
        self._lblFechaHasta.setVisible(True)
        self._lblValidacionFechas.setVisible(True)

    def tomarFechaDesdeYHasta(self):
        if self._gestor is not None:
            fechaDesde = self._fechaDesde.date().toPyDate()
            fechaHasta = self._fechaHasta.date().toPyDate()
            sonValidas = self._gestor.tomarFechaDesdeYHasta(fechaDesde, fechaHasta)
            if sonValidas:
                self._lblValidacionFechas.setText(
                    "El rango de fechas seleccionado es válido")

            else:
                self._lblValidacionFechas.setText(
                    "La fecha desde no puede ser mayor que la fecha hasta")

