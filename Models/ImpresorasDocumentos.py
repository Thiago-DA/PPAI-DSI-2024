import xlsxwriter
from datetime import datetime
from Interfaces.Impresora import ImpresoraReportes

class ImpresoraExcel(ImpresoraReportes):
    def crearReporteVinos(self, datosReporte):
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
            # Remove Windows incompatible characters
            fechaHoraActual = datetime.now().strftime("%Y-%m-%d %H.%M.%S")
            fechaHoraActual.replace(":", "-")
            # Create an new Excel file and add a worksheet.
            workbook = xlsxwriter.Workbook(
                f'Reporte {tipoReseña} ({fechaDesde}-{fechaHasta}) generado en {fechaHoraActual}.xlsx'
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
            return [True, ""]
        except:
            return [False, ""]


class ImpresoraPDF(ImpresoraReportes):
    def crearReporteVinos(self, datosReporte):
        return [False, "Formato de reporte aún no implementado"]
