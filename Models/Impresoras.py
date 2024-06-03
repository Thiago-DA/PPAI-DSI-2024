import xlsxwriter
from datetime import datetime
from Interfaces.Impresora import ImpresoraReportes

class ImpresoraExcel(ImpresoraReportes):
    def crearReporte(self, tipoReseña, fechaDesde, fechaHasta, vinos, califs, precios, varietales, nombresBod, regionesBod, paisesBod):
        # Create an new Excel file and add a worksheet.
        workbook = xlsxwriter.Workbook(
            f'Reporte {tipoReseña} ({fechaDesde}-{fechaHasta}) generado en {datetime.now()}.xlsx'
        )
        worksheet = workbook.add_worksheet()

        # Widen the columns to make the text clearer.
        worksheet.set_column('A:G', 20)

        # Add a bold format to use to highlight cells.
        bold = workbook.add_format({'bold': True})

        # Write the headers
        worksheet.write('A1', 'Vino', bold)
        worksheet.write('B1', 'Calificación', bold)
        worksheet.write('C1', 'Precio', bold)
        worksheet.write('D1', 'Varietal', bold)
        worksheet.write('E1', 'Bodega', bold)
        worksheet.write('F1', 'Región', bold)
        worksheet.write('G1', 'País', bold)

        # Write the data
        for i in range(len(vinos)):
            worksheet.write(f'A{i+2}', str(vinos[i]))
            worksheet.write(f'B{i+2}', str(califs[i]))
            worksheet.write(f'C{i+2}', str(precios[i]))
            worksheet.write(f'D{i+2}', str(varietales[i]))
            worksheet.write(f'E{i+2}', str(nombresBod[i]))
            worksheet.write(f'F{i+2}', str(regionesBod[i]))
            worksheet.write(f'G{i+2}', str(paisesBod[i]))

        workbook.close()
        return ""


class ImpresoraPantalla(ImpresoraReportes):
    def crearReporte(self, tipoReseña, fechaDesde, fechaHasta, vinos, califs, precios, varietales, nombresBod, regionesBod, paisesBod):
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
        return txtReporte


class ImpresoraPDF(ImpresoraReportes):
    def crearReporte(self, tipoReseña, fechaDesde, fechaHasta, vinos, califs, precios, varietales, nombresBod, regionesBod, paisesBod):
        pass
