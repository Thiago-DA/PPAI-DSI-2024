from datetime import date
from Models.Vino import Vino
from Models.Pais import Pais


class GestorGenReporteRankingVinos(object):

    """Gestor encargado de controlar y coordinar
    la lógica del negocio para generar un Excel
    con el ranking de los vinos"""

    # Faltan atributos para el gestor, van a ir apareciendo conforme se programe...
    def __init__(self, pantalla, tiposReseña:list[str], paises:list[Pais], vinos:list[Vino]):
        self._fechaDesde = date(1970, 1, 1)
        self._fechaHasta  = date(1970, 1, 1)
        self._pantalla = pantalla
        self._tiposReseña = tiposReseña
        self._paises = paises
        self._vinos = vinos
        self._tipoReseñaSel = ""
        self._tipoReporteSel = ""
        self._promediosSommelier = []
        self._vinosFiltrados = []
        

    @property
    def fechaDesde(self) -> date:
        """Filtrar reseñas realizadas desde esta fecha"""
        return self._fechaDesde

    @fechaDesde.setter
    def fechaDesde(self, value: date):
        self._fechaDesde = value


    @property
    def fechaHasta(self) -> date:
        """Filtrar reseñas realizadas hasta no más de esta fecha"""
        return self._fechaHasta

    @fechaHasta.setter
    def fechaHasta(self, value: date):
        self._fechaHasta = value


    @property
    def tipoReseña(self) -> str:
        """Ni idea"""
        return self._tipoReseñaSel

    @tipoReseña.setter
    def tipoReseña(self, value: str):
        self._tipoReseñaSel = value


    @property
    def tipoReporte(self) -> str:
        """Define el formato de salida del reporte"""
        return self._tipoReporteSel

    @tipoReporte.setter
    def tipoReporte(self, value: str):
        self._tipoReporteSel = value

        
    @property
    def promedioSommelier(self) -> list:
        """Resultado del promedio de únicamente todas las reseñas realizadas por sommeliers"""
        return self._promediosSommelier

    @promedioSommelier.setter
    def promedioSommelier(self, value: list):
        self._promediosSommelier = value


    def generarRankingVinos(self):
        """Método que inicia la lógica de negocio"""
        self._pantalla.solicitarFechaDesdeYHasta(gestor=self)


    def tomarFechaDesdeYHasta(self, fechaDesde:date, fechaHasta:date):
        """Almacena las fechas desde y hasta para filtrar reseñas """
        self.fechaDesde = fechaDesde
        self.fechaHasta = fechaHasta
        return self.validarFechas()


    def validarFechas(self):
        """Valida que la fecha desde no sea mayor a la fecha hasta"""
        # Si las fechas son iguales entonces se toman todas las de un solo día
        sonValidas = self.fechaDesde <= self.fechaHasta
        self._pantalla.solicitarTipoReseña(sonValidas, self._tiposReseña)
        return sonValidas


    def tomarTipoReseña(self, tipo:str):
        """Almacena el tipo de reseña seleccionado por el usuario """
        self.tipoReseña = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self._pantalla.mostrarYSolicitarTiposReporte(habilitado)


    def tomarTipoReporte(self, tipo:str):
        """Almacena el tipo de reporte seleccionado por el usuario"""
        self.tipoReporte = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self._pantalla.solicitarConfirmaciónGenReporte(habilitado)


    def buscarVinosParaReporte(self, tipo):
        for vino in self._vinos:
            if vino.tieneReseña():
                if tipo == "De Sommelier":
                    if vino.tieneReseñasPremiumEnPeriodo(self.fechaDesde, self.fechaHasta):
                        self._vinosFiltrados.append(vino)
                elif tipo == "Normales":
                    pass
                elif tipo == "De Amigos":
                    pass


    def calcularPromedioReseñas(self):
        for vino in self._vinosFiltrados:
            self._promediosSommelier.append(vino.calcularPromedioReseñasPremium())
            

    def generarReporte(self):
        try:
            nombresVinos = []
            calificacionesVinos = []
            preciosVinos = []
            varietalesVinos = []
            nombresBodegas = []
            regionesBodegas = []
            paisesBodegas = []

            ct = 0
            for vino in self._vinosFiltrados:
                if ct <= 9:
                    nombresVinos.append(vino.nombre)
                    calificacionesVinos.append(self._promediosSommelier[ct])
                    preciosVinos.append(vino.precioARS)
                    varietalesVinos.append(vino.varietal)
                    nombresBodegas.append(vino.getNombreBodega())
                    region = vino.getRegiónBodega()
                    regionesBodegas.append(region)
                    paisesBodegas.append(self.getPaisBodega(region))
                    ct += 1
            ct = 0
            if self.tipoReporte == "PDF":
                self._pantalla.informarGeneraciónExitosa(False, "Formato de reporte aún no implementado")
            elif self.tipoReporte == "Pantalla":
                self._pantalla.informarGeneraciónExitosa(False, "Formato de reporte aún no implementado")
            elif self.tipoReporte == "Excel":
            #   self._impresoraReportes.exportarExcel(nombresVinos, preciosVinos, nombresBodegas, regionesBodegas, paisesBodegas)
                cantItems = len(nombresVinos)
                if cantItems < 1:
                    self._pantalla.informarGeneraciónExitosa(False, "No hay vinos que correspondan a los filtros seleccionados")
                else:
                    print("")
                    print("----------------------------------")
                    print("")
                    for i in range(len(nombresVinos)):
                        print(f"Nombre vino: {nombresVinos[i]}")
                        print(f"Calificación: {calificacionesVinos[i]}")
                        print(f"Precio vino: {preciosVinos[i]}")
                        print(f"Varietal vino: {varietalesVinos[i]}")
                        print(f"Nombre bodega: {nombresBodegas[i]}")
                        print(f"Región bodega: {regionesBodegas[i]}")
                        print(f"País bodega: {paisesBodegas[i]}")
                        print("")
                        print("----------------------------------")
                        print("")
                    self._pantalla.informarGeneraciónExitosa(True)

        except:
            self._pantalla.informarGeneraciónExitosa(False)

        # Resetear los valores de los atributos para poder generar más de una vez
        for vino in self._vinos:
            vino.reseñasPremiumEnPeriodo = []
        self._vinosFiltrados = []
        self._promediosSommelier = []




    def tomarConfirmaciónGenReporte(self):
        """
        Busca toda la información para generar el reporte
        y llama al método que lo genera
        """
        self.buscarVinosParaReporte(self.tipoReseña)

        try:
            self.calcularPromedioReseñas()
        except:
            self._pantalla.informarNoHayReseñasPremium()
            return

        self.ordenarPorCalificación()
        self.generarReporte()


    def ordenarPorCalificación(self):
        """TODO)) Ordena los vinos según su promedio de reseñas """
        cantPromedios = len(self._promediosSommelier)
        prom = self._promediosSommelier[:]
        vinoProm = self._vinosFiltrados[:]
        # Bubble sort
        for i in range(cantPromedios):
            for j in range(cantPromedios - i - 1):
                if prom[j] < prom[j + 1]:
                    prom[j + 1], prom[j] = prom[j], prom[j + 1]
                    # Si reordeno la calificación, también tengo que reordenar el vino
                    # para poder asociar ambos más tarde
                    vinoProm[j + 1], vinoProm[j] = vinoProm[j], vinoProm[j + 1]

        self._promediosSommelier = prom
        self._vinosFiltrados = vinoProm


    def getPaisBodega(self, región):
        """TODO)) Devuelve el país en el que se encuentra una bodega"""
        for pais in self._paises:
            if pais.esTuRegión(región):
                return pais.nombre
        return None


    def informarGeneraciónExitosa(self):
        """TODO)) Muestra un mensaje de éxito por pantalla"""
        pass

