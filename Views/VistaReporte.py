from PyQt6.QtGui import QTextCursor
from PyQt6.QtWidgets import QDialog, QPushButton, QTextEdit, QVBoxLayout, QWidget
from Interfaces.Impresora import ImpresoraReportes
from datetime import date, datetime


class ImpresoraPantalla(ImpresoraReportes):
    def crearReporteVinos(self, datosReporte) -> list:
        try:
            tipoReseña = datosReporte[0]
            fechaDesde = datosReporte[1]
            fechaHasta = datosReporte[2]
            vinos = datosReporte[3]
            califs = datosReporte[4]
            precios = datosReporte[5]
            varietales = datosReporte[6]
            nombresBod = datosReporte[7]
            regionesBod = datosReporte[8]
            paisesBod = datosReporte[9]
        except:
            return [False, ""]

        txtReporte = f"Reporte {tipoReseña} ({fechaDesde}-{fechaHasta}) generado en {datetime.now()}\n"
        txtReporte += "\n----------------------------------\n"
        for i in range(len(vinos)):
            txtReporte += f"Nombre vino: {vinos[i]}\n"
            txtReporte += f"Calificación: {califs[i]}\n"
            txtReporte += f"Precio vino: {precios[i]}\n"
            txtReporte += f"Varietal vino: {varietales[i]}\n"
            txtReporte += f"Nombre bodega: {nombresBod[i]}\n"
            txtReporte += f"Región bodega: {regionesBod[i]}\n"
            txtReporte += f"País bodega: {paisesBod[i]}\n"
            txtReporte += "\n----------------------------------\n"

        try:
            VentanaReporte().mostrarReporteEnPantalla(txtReporte)
            return [True, ""]
        except:
            return [False, ""]

class VentanaReporte(QWidget):
    def mostrarReporteEnPantalla(self, reporte):
        dlg = QDialog(self)
        dlg.setWindowTitle("Reporte")
        dlg.setFixedSize(600, 480)

        lineasReporte = reporte.splitlines()
        txtReporte = QTextEdit()
        txtReporte.setReadOnly(True)
        for linea in lineasReporte:
            txtReporte.append(linea)
        txtReporte.moveCursor(txtReporte.textCursor().MoveOperation.Start)

        btnCerrar = QPushButton("Cerrar")
        btnCerrar.clicked.connect(dlg.close)

        lytReporte = QVBoxLayout()
        lytReporte.addWidget(txtReporte)
        lytReporte.addWidget(btnCerrar)

        dlg.setLayout(lytReporte)
        dlg.exec()

