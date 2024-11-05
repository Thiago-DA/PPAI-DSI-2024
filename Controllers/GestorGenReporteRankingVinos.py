from datetime import date
from Interfaces.Impresora import ImpresoraReportes
from Services.reseñaService import ReseñaService
from Services.vinosService import VinoService
from Services.paisService import PaisService


class GestorGenReporteRankingVinos(object):

    """Gestor encargado de controlar y coordinar
    la lógica del negocio para generar un Excel
    con el ranking de los vinos"""

    # Faltan atributos para el gestor, van a ir apareciendo conforme se programe...
    def __init__(self):
        self._fechaDesde = date(1970, 1, 1)
        self._fechaHasta  = date(1970, 1, 1)
        self._tiposReseña = []
        self._paises = []
        self._vinos = []
        self._tipoReseñaSel = ""
        self._impresoraReporte = None
        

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
    def tiposReseña(self) -> list:
        """Todos los tipos de reseña disponibles"""
        return self._tiposReseña

    @tiposReseña.setter
    def tiposReseña(self, value: list):
        self._tiposReseña = value


    @property
    def paises(self) -> list:
        """Todos los países disponibles en el sistema"""
        return self._paises

    @paises.setter
    def paises(self, value: list):
        self._paises = value


    @property
    def vinos(self) -> list:
        """Todos los vinos disponibles en el sistema"""
        return self._vinos

    @vinos.setter
    def vinos(self, value: list):
        self._vinos = value


    @property
    def tipoReseñaSel(self) -> str:
        """Tipo de reseña seleccionada en pantalla"""
        return self._tipoReseñaSel

    @tipoReseñaSel.setter
    def tipoReseñaSel(self, value: str):
        self._tipoReseñaSel = value


    @property
    def impresoraReporte(self):
        """Define el formato de salida del reporte"""
        return self._impresoraReporte

    @impresoraReporte.setter
    def impresoraReporte(self, value: ImpresoraReportes):
        self._impresoraReporte = value

        
    @property
    def promediosSommelier(self) -> list:
        """Resultado del promedio de únicamente todas las reseñas realizadas por sommeliers"""
        return self._promediosSommelier

    @promediosSommelier.setter
    def promediosSommelier(self, value: list):
        self._promediosSommelier = value


    def generarRankingVinos(self, pantalla):
        """Método que inicia la lógica de negocio"""
        self.paises = PaisService().crearPaises()
        self.vinos = VinoService().crearVinos()
        self.tiposReseña = ReseñaService().getTiposReseña()
        self._pantalla = pantalla
        self._pantalla.solicitarFechaDesdeYHasta()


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
        self.tipoReseñaSel = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self._pantalla.mostrarYSolicitarTiposReporte(habilitado)


    def tomarTipoReporte(self, tipo:ImpresoraReportes):
        """Almacena el tipo de reporte seleccionado por el usuario"""
        self.impresoraReporte = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self._pantalla.solicitarConfirmaciónGenReporte(habilitado)


    def buscarVinosConReseñas(self, tipo):
        for vino in self._vinos:
            if vino.tieneReseña():
                if tipo == "De Sommelier":
                    if vino.tieneReseñasPremiumEnPeriodo(self.fechaDesde, self.fechaHasta):
                        return True
                    else:
                        raise(LookupError)
                elif tipo == "Normales":
                    pass
                elif tipo == "De Amigos":
                    pass


    def calcularPromedioReseñas(self, tipo):
        for vino in self._vinos:
            if vino.tieneReseña():
                if tipo == "De Sommelier":
                    vino.calcularPromedioReseñasPremium(self.fechaDesde, self.fechaHasta)
                elif tipo == "Normales":
                    pass
                elif tipo == "De Amigos":
                    pass
            

    def generarReporte(self, vinosOrdenados:list):
        try:
            nombresVinos = []
            calificacionesVinos = []
            preciosVinos = []
            varietalesVinos = []
            nombresBodegas = []
            regionesBodegas = []
            paisesBodegas = []

            vinosParseados = 0
            for vino in vinosOrdenados:
                if vinosParseados <= 9:
                    nombresVinos.append(vino.nombre)
                    calificacionesVinos.append(vino.promedioPremium)
                    preciosVinos.append(vino.precioARS)
                    varietalesVinos.append(vino.varietal)
                    nombresBodegas.append(vino.getNombreBodega())

                    region = vino.getRegiónBodega()
                    regionesBodegas.append(region)
                    paisesBodegas.append(self.getPaisBodega(region))
                    vinosParseados += 1
            vinosParseados = 0

            datosReporte = [
                self.tipoReseñaSel, self.fechaDesde, self.fechaHasta,
                nombresVinos, calificacionesVinos, preciosVinos,
                varietalesVinos, nombresBodegas, regionesBodegas, paisesBodegas
            ]

            cantItems = len(calificacionesVinos)
            if cantItems < 1:
                self._pantalla.informarEstadoGeneraciónReporte(
                    False, "No hay vinos que correspondan a los filtros seleccionados"
                )
                self.resetearAtributos()
                return

            if self.impresoraReporte is not None:
                # [0]: bool; [1]: mensaje de error, si es que lo hay
                fueExitosaYMensajeError = self.impresoraReporte.crearReporteVinos(datosReporte)
                self._pantalla.informarEstadoGeneraciónReporte(fueExitosaYMensajeError[0], fueExitosaYMensajeError[1])
                self.resetearAtributos()
            else:
                # This should NEVER happen, but just in case
                self._pantalla.informarEstadoGeneraciónReporte(
                    False, "Código del error: CHORIPÁN, contacte al administrador del sistema."
                )


        except:
            self._pantalla.informarEstadoGeneraciónReporte(False)
            self.resetearAtributos()


    # Resetear los valores de los atributos para poder generar más de una vez
    def resetearAtributos(self):
        for vino in self._vinos:
            vino.reseñasPremiumEnPeriodo = []
        self._vinosFiltrados = []
        self._promediosSommelier = []


    def tomarConfirmaciónGenReporte(self):
        """
        Busca toda la información para generar el reporte
        y llama al método que lo genera
        """

        try:
            self.buscarVinosConReseñas(self.tipoReseñaSel)
        except LookupError:
            self._pantalla.informarNoHayReseñasPremium()
            return

        self.calcularPromedioReseñas(self.tipoReseñaSel)
        self.generarReporte(self.ordenarPorCalificaciónPremium()) # pasar vinosOrdenados como argumento


    def ordenarPorCalificaciónPremium(self):
        """Ordena los vinos según su promedio de reseñas premium"""
        # TODO)) Tomo _promediosSommelier de dentro de cada vino 

        vinosOrdenados = []
        for vino in self._vinos:
            try:
                # Slow
                if len(vinosOrdenados) > 0:
                    for index, vinoOrd in enumerate(vinosOrdenados):
                        if vino.promedioPremium >= vinoOrd.promedioPremium:
                            vinosOrdenados.insert(index, vino)
                            break
                        else:
                            if index + 1 == len(vinosOrdenados):
                                vinosOrdenados.append(vino)
                else:
                    vinosOrdenados.append(vino)
            except:
                # Ese vino no tiene promedio premium
                pass
        return vinosOrdenados


    def getPaisBodega(self, región):
        """TODO)) Devuelve el país en el que se encuentra una bodega"""
        for pais in self._paises:
            if pais.esTuRegión(región):
                return pais.nombre
        return None

