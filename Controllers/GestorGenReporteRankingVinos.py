from datetime import date
from Models.Vino import Vino
from Views.VistaGenReporteRankingVinos import WindowGenReporte


class GestorGenReporteRankingVinos(object):

    """Gestor encargado de controlar y coordinar
    la lógica del negocio para generar un Excel
    con el ranking de los vinos"""

    # Faltan atributos para el gestor, van a ir apareciendo conforme se programe...
    def __init__(self, pantalla):
        self._fechaDesde = date(1970, 1, 1)
        self._fechaHasta  = date(1970, 1, 1)
        self._tipoReseña = "Tipo 1"
        self._tipoReporte = "Excel"
        self._promedioSommelier = 0
        self.pantalla = pantalla
        # self.pantalla = pantalla(self)
        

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
    def promedioSommelier(self) -> float:
        """Resultado del promedio de únicamente todas las reseñas realizadas por sommeliers"""
        return self._promedioSommelier

    @promedioSommelier.setter
    def promedioSommelier(self, value: float):
        self._promedioSommelier = value


    def generarRankingVinos(self):
        """TODO)) Método que inicia la lógica de negocio"""
        self.pantalla.solicitarFechaDesdeYHasta(gestor=self)


    def tomarFechaDesdeYHasta(self, fechaDesde:date, fechaHasta:date):
        """Almacena las fechas desde y hasta para filtrar reseñas """
        self.fechaDesde = fechaDesde
        self.fechaHasta = fechaHasta
        return self.validarFechas()


    def validarFechas(self):
        """Valida que la fecha desde no sea mayor a la fecha hasta"""
        # Si las fechas son iguales entonces se toman todas las de un solo día
        sonValidas = self.fechaDesde <= self.fechaHasta
        self.pantalla.solicitarTipoReseña(sonValidas)
        return sonValidas


    def tomarTipoReseña(self, tipo:str):
        """Almacena el tipo de reseña seleccionado por el usuario """
        self.tipoReseña = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self.pantalla.mostrarYSolicitarTiposReporte(habilitado)


    def tomarTipoReporte(self, tipo:str):
        """Almacena el tipo de reporte seleccionado por el usuario"""
        self.tipoReporte = tipo


    def generarReporte(self):
        """TODO)) """
        pass


    def tomarConfirmaciónGenReporte(self):
        """TODO)) """
        self.generarReporte()


    def validarFechaEnPeriodo(self):
        """
        TODO))
        Valida que las fechas correspondientes
        a cada reseña estén dentro
        del período ingresado por pantalla
        """
        pass


    def ordenarPorCalificación(self):
        """TODO)) Ordena los vinos según su promedio de reseñas """
        pass


    def getPaisBodega(self):
        """TODO)) Devuelve el país en el que se encuentra una bodega"""
        pass


    def informarGeneraciónExitosa(self):
        """TODO)) Muestra un mensaje de éxito por pantalla"""
        pass

