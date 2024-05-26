from datetime import date
from Models.Vino import Vino
from Models.Reseña import Reseña


class GestorGenReporteRankingVinos(object):

    """Gestor encargado de controlar y coordinar
    la lógica del negocio para generar un Excel
    con el ranking de los vinos"""

    # Faltan atributos para el gestor, van a ir apareciendo conforme se programe...
    def __init__(self, pantalla, vinos:list[Vino]):
        self._fechaDesde = date(1970, 1, 1)
        self._fechaHasta  = date(1970, 1, 1)
        self._tipoReseña = "Tipo 1"
        self._tipoReporte = "Excel"
        self._promediosSommelier = []
        self._pantalla = pantalla
        self._vinos = vinos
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
        return self._tipoReseña

    @tipoReseña.setter
    def tipoReseña(self, value: str):
        self._tipoReseña = value


    @property
    def tipoReporte(self) -> str:
        """Define el formato de salida del reporte"""
        return self._tipoReporte

    @tipoReporte.setter
    def tipoReporte(self, value: str):
        self._tipoReporte = value

        
    @property
    def promedioSommelier(self) -> list:
        """Resultado del promedio de únicamente todas las reseñas realizadas por sommeliers"""
        return self._promediosSommelier

    @promedioSommelier.setter
    def promedioSommelier(self, value: list):
        self._promediosSommelier = value


    def generarRankingVinos(self):
        """TODO)) Método que inicia la lógica de negocio"""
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
        self._pantalla.solicitarTipoReseña(sonValidas)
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


    def buscarVinosParaReporte(self):
        for vino in self._vinos:
            if vino.tieneReseña():
                if vino.tieneReseñasPremiumEnPeriodo(self.fechaDesde, self.fechaHasta):
                    self._vinosFiltrados.append(vino)


    def calcularPromedioReseñas(self):
        for vino in self._vinosFiltrados:
            self._promediosSommelier.append(vino.calcularPromedioReseñasPremium())
            

    def generarReporte(self):
        """TODO)) """
        pass


    def tomarConfirmaciónGenReporte(self):
        """
        Busca toda la información para generar el reporte
        y llama al método que lo genera
        """
        self.buscarVinosParaReporte()

        try:
            self.calcularPromedioReseñas()
        except:
            self._pantalla.informarNoHayReseñasPremium()
            return

        self.ordenarPorCalificación()
        # TODO)) QUITAR PRINT!
        print(self._promediosSommelier)
        self.generarReporte()


    def ordenarPorCalificación(self):
        """TODO)) Ordena los vinos según su promedio de reseñas """
        cantPromedios = len(self._promediosSommelier)
        prom = self._promediosSommelier[:]
        # Bubble sort
        for i in range(cantPromedios):
            for j in range(cantPromedios - i - 1):
                if prom[j] < prom[j + 1]:
                    prom[j + 1], prom[j] = prom[j], prom[j + 1]

        self._promediosSommelier = prom


    def getPaisBodega(self):
        """TODO)) Devuelve el país en el que se encuentra una bodega"""
        pass


    def informarGeneraciónExitosa(self):
        """TODO)) Muestra un mensaje de éxito por pantalla"""
        pass

