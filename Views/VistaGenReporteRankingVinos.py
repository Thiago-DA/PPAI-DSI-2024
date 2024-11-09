from PyQt6.QtCore import Qt, QDateTime
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QComboBox, QDialog, QHBoxLayout, QLabel, QMainWindow, QMessageBox, QPushButton, QStyle, QTextEdit, QVBoxLayout, QWidget, QDateEdit
from Controllers.GestorGenReporteRankingVinos import GestorGenReporteRankingVinos
from Models.ImpresorasDocumentos import ImpresoraExcel, ImpresoraPDF
from Views.VistaReporte import ImpresoraPantalla

qa = Qt.AlignmentFlag  # Simplemente para escribir menos

class WindowGenReporte(QMainWindow):
    def __init__(self, ventanaPrincipal):
        # When you subclass a Qt class you must always call the
        # super __init__ function to allow Qt to set up the object.
        super().__init__(ventanaPrincipal)
        self.setWindowTitle("Generar Reporte Ranking Vinos")
        self.setFixedSize(600, 480)
        self.construirUI()
        self._ventanaPrincipal = ventanaPrincipal
        self._gestor = GestorGenReporteRankingVinos()
        self._gestor.generarRankingVinos(self)

    def solicitarFechaDesdeYHasta(self):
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

    def solicitarTipoReseña(self, toggleCombo: bool, tipos: list):
        self._frameReseñas.solicitarTipoResenia(toggleCombo, self._gestor, tipos)

    def mostrarYSolicitarTiposReporte(self, toggleCombo: bool):
        self._frameReportes.mostrarYSolicitarTiposReporte(toggleCombo, self._gestor)

    def solicitarConfirmaciónGenReporte(self, toggleAceptar: bool):
        self._frameBotones.toggleAceptar(toggleAceptar, self._gestor)

    def informarNoSePudoGenerarReporte(self, msgPersonalizado):
        dlg = QMessageBox(self)
        dlg.setWindowTitle("Generación de Reporte")
        dlg.setText(msgPersonalizado)
        dlg.setIcon(QMessageBox.Icon.Warning)
        dlg.setStandardButtons(QMessageBox.StandardButton.Ok)
        button = dlg.exec()
        if button == QMessageBox.StandardButton.Ok:
            dlg.close()

    def informarEstadoGeneraciónReporte(self, fueExitosa, msgPersonalizado=""):
        dlg = QMessageBox(self)
        dlg.setWindowTitle("Generación de Reporte")
        if fueExitosa:
            dlg.setText("El reporte fue generado con éxito")
            if msgPersonalizado != "":
                dlg.setText(msgPersonalizado)
            dlg.setIcon(QMessageBox.Icon.Information)
        else:
            dlg.setText("Ocurrió un error al generar el reporte")
            if msgPersonalizado != "":
                dlg.setText(msgPersonalizado)
            dlg.setIcon(QMessageBox.Icon.Warning)
        dlg.setStandardButtons(QMessageBox.StandardButton.Ok)

        # Si ya le aparece el reporte en la pantalla al usuario,
        # no hay por qué reafirmarle que se generó el reporte
        if fueExitosa and self._frameReportes.tipoReporteSel == "Pantalla":
            return

        button = dlg.exec()
        if button == QMessageBox.StandardButton.Ok:
            dlg.close()

    # Override el método de QMainWindow que se encarga de cerrar la ventana
    # para que vuelva a mostrar la ventana principal
    def closeEvent(self, a0):
        if a0 is not None:
            if self.windowTitle() != "Administración de Bonvino":
                self._ventanaPrincipal.show()
            a0.accept()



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
                # Cerrar la ventana de generación de reportes
                parent_window.close()

    def aceptar(self):
        if self._gestor is not None:
            self._gestor.tomarConfirmaciónGenReporte()


class ComboBox(QWidget):
    """Genera un ComboBox + label reutilizable"""

    def __init__(self):
        super().__init__()

    def createLayout(self, label, combo):
        lytCombo = QHBoxLayout()
        lytCombo.addWidget(label)
        lytCombo.addWidget(combo)
        return lytCombo

    def createLabel(self, text):
        label = QLabel(text)
        label.setVisible(False)
        return label
    
    def createCombo(self):
        combo = QComboBox()
        combo.setVisible(False)
        combo.setDisabled(True)
        return combo

    def loadCombo(self, combo, items, connection):
        for item in items:
            combo.addItem(item)
        combo.currentTextChanged.connect(connection)

    def toggleCombo(self, combo, label, toggle, métodoGestor):
        combo.setVisible(toggle)
        label.setVisible(toggle)
        combo.setDisabled(not toggle)
        if not toggle:
            combo.setCurrentIndex(-1)
            métodoGestor(None)
        

class Reportes(ComboBox):
    def __init__(self):
        super().__init__()
        self._tiposReportes = []
        self._gestor = None
        self._ultimoIndex = 0
        self.tipoReporteSel = None
        self.construirUI()

    def construirUI(self):
        self._lblTipoReporte = super().createLabel("Tipo de reporte:")
        self._cmbTipoReporte = super().createCombo()
        lytReporte = super().createLayout(self._lblTipoReporte, self._cmbTipoReporte)

        self.setLayout(lytReporte)

    def mostrarYSolicitarTiposReporte(self, toggle, gestor):
        self._gestor = gestor
        if self._tiposReportes == []:
            self._tiposReportes = [ "Excel", "PDF", "Pantalla" ]
            super().loadCombo(self._cmbTipoReporte, self._tiposReportes, self.tomarTipoReporte)

        self._cmbTipoReporte.setCurrentIndex(self._ultimoIndex)
        super().toggleCombo(self._cmbTipoReporte, self._lblTipoReporte, toggle, self._gestor.tomarTipoReporte)

    def tomarTipoReporte(self):
        tipo = self._cmbTipoReporte.currentText()
        if self._cmbTipoReporte.currentIndex() != -1:
            self._ultimoIndex = self._cmbTipoReporte.currentIndex()
        if tipo != "" or tipo != None:
            self.tipoReporteSel = tipo
            if self._gestor is not None:
                interfazImpresora = None
                if tipo == "Excel":
                    interfazImpresora = ImpresoraExcel()
                elif tipo == "PDF":
                    interfazImpresora = ImpresoraPDF()
                elif tipo == "Pantalla":
                    interfazImpresora = ImpresoraPantalla()
                self._gestor.tomarTipoReporte(interfazImpresora)


class Reseñas(ComboBox):
    def __init__(self):
        super().__init__()
        self._tiposResenias = [] 
        self._gestor = None
        self._ultimoIndex = 0
        self.construirUI()

    def construirUI(self):
        self._lblTipoReseña = super().createLabel("Tipo de reseña:")
        self._cmbTipoResenia = super().createCombo()
        lytReseña = super().createLayout(self._lblTipoReseña, self._cmbTipoResenia)

        self.setLayout(lytReseña)

    def solicitarTipoResenia(self, toggle, gestor, tiposReseña):
        combo = self._cmbTipoResenia
        label = self._lblTipoReseña
        self._gestor = gestor
        # Cargar el combo
        if self._tiposResenias == []:
            self._tiposResenias = tiposReseña
            super().loadCombo(combo, self._tiposResenias, self.tomarTipoResenia)

        self._cmbTipoResenia.setCurrentIndex(self._ultimoIndex)
        super().toggleCombo(combo, label, toggle, self._gestor.tomarTipoReseña)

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

