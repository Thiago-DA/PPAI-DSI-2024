from datetime import date
from Interfaces.Impresora import ImpresoraReportes
from Interfaces.Iiterable import Iiterable
from Interfaces.Iiterador import Iiterador
from Services.reseñaService import ReseñaService
from Services.vinosService import VinoService
from Services.paisService import PaisService
from Models import VinoIterator


class GestorGenReporteRankingVinos(object,):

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
        #self._iteradorVino = None
        
    @property
    def promediosSommelier(self) -> list:
        """Resultado del promedio de únicamente todas las reseñas realizadas por sommeliers"""
        return self._promediosSommelier

    @promediosSommelier.setter
    def promediosSommelier(self, value: list):
        self._promediosSommelier = value


    def generarRankingVinos(self, pantalla):
        """Método que inicia la lógica de negocio"""
        self._paises = PaisService().crearPaises()
        self._vinos = VinoService().crearVinos()
        self._tiposReseña = ReseñaService().getTiposReseña()
        self._pantalla = pantalla
        self._pantalla.solicitarFechaDesdeYHasta()


    def tomarFechaDesdeYHasta(self, fechaDesde:date, fechaHasta:date):
        """Almacena las fechas desde y hasta para filtrar reseñas """
        self._fechaDesde = fechaDesde
        self._fechaHasta = fechaHasta
        return self.validarFechas()


    def validarFechas(self):
        """Valida que la fecha desde no sea mayor a la fecha hasta"""
        # Si las fechas son iguales entonces se toman todas las de un solo día
        sonValidas = self._fechaDesde <= self._fechaHasta
        self._pantalla.solicitarTipoReseña(sonValidas, self._tiposReseña)
        return sonValidas


    def tomarTipoReseña(self, tipo:str|None):
        """Almacena el tipo de reseña seleccionado por el usuario """
        self._tipoReseñaSel = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self._pantalla.mostrarYSolicitarTiposReporte(habilitado)


    def tomarTipoReporte(self, tipo:ImpresoraReportes|None):
        """Almacena el tipo de reporte seleccionado por el usuario"""
        self._impresoraReporte = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self._pantalla.solicitarConfirmaciónGenReporte(habilitado)


    # def buscarVinosConReseñas(self, tipo):
    #     for vino in self._vinos:
    #         if tipo == "De Sommelier":
    #             if vino.tieneReseñasPremiumEnPeriodo(self._fechaDesde, self._fechaHasta):
    #                 return True
    #             else:
    #                 raise(LookupError)
    #         elif tipo == "Normales":
    #             pass
    #         elif tipo == "De Amigos":
    #             pass

    def buscarVinosConReseñas(self, tipo): #como creo el iterador desde aca?
        iterador = VinoIterator(self._vinos)
        iterador.Primero()
        while not iterador.HaTerminado():
            vino = iterador.Actual()
            if tipo == "De Sommelier":
                if vino.tieneReseñasPremiumEnPeriodo(self._fechaDesde, self._fechaHasta):
                    return True
                else:
                    iterador.Siguiente()
            elif tipo == "Normales":
                pass
            elif tipo == "De Amigos":
                pass
            raise(LookupError)

    # def calcularPromedioReseñas(self, tipo):
    #     for vino in self._vinos:
    #         if tipo == "De Sommelier":
    #             if vino.tieneReseñasPremiumEnPeriodo(self._fechaDesde, self._fechaHasta):
    #                 vino.calcularPromedioReseñasPremium(self._fechaDesde, self._fechaHasta)
    #         elif tipo == "Normales":
    #             pass
    #         elif tipo == "De Amigos":
    #             pass
    def calcularPromedioReseñas(self, tipo): #creo otro o asigno a una variable y reuso el mismo iterador?
        iterador = VinoIterator(self._vinos)
        self.iterador.Primero()
        while not iterador.HaTerminado():
            vino = iterador.Actual()
            if tipo == "De Sommelier":
                if vino.tieneReseñasPremiumEnPeriodo(self._fechaDesde, self._fechaHasta):
                    vino.calcularPromedioReseñasPremium(self._fechaDesde, self._fechaHasta)
            elif tipo == "Normales":
                pass
            elif tipo == "De Amigos":
                pass
            iterador.Siguiente()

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
                self._tipoReseñaSel, self._fechaDesde, self._fechaHasta,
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

            if self._impresoraReporte is not None:
                # [0]: bool; [1]: mensaje de error, si es que lo hay
                fueExitosaYMensajeError = self._impresoraReporte.crearReporteVinos(datosReporte)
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
            vino.promedioPremium = None


    def tomarConfirmaciónGenReporte(self):
        """
        Busca toda la información para generar el reporte
        y llama al método que lo genera
        """

        try:
            self.buscarVinosConReseñas(self._tipoReseñaSel)
        except LookupError:
            self._pantalla.informarNoSePudoGenerarReporte("No hay reseñas suficientes para generar un reporte")
            return

        self.calcularPromedioReseñas(self._tipoReseñaSel)
        try:
            self.generarReporte(self.ordenarPorCalificaciónPremium())
        except:
            self._pantalla.informarNoSePudoGenerarReporte("Caso alternativo no implementado")


    # def ordenarPorCalificaciónPremium(self):
    #     """Ordena los vinos según su promedio de reseñas premium"""
    #     # TODO)) Tomo _promediosSommelier de dentro de cada vino 

    #     vinosOrdenados = []
    #     for vino in self._vinos:
    #         if vino.tieneReseñasPremiumEnPeriodo(self._fechaDesde, self._fechaHasta):
    #             if len(vinosOrdenados) > 0:
    #                 for index, vinoOrd in enumerate(vinosOrdenados):
    #                     if vino.promedioPremium >= vinoOrd.promedioPremium:
    #                         vinosOrdenados.insert(index, vino)
    #                         break
    #                     else:
    #                         if index + 1 == len(vinosOrdenados):
    #                             vinosOrdenados.append(vino)
    #             else:
    #                 vinosOrdenados.append(vino)
    #     return vinosOrdenados
    
    def ordenarPorCalificaciónPremium(self):
        """Ordena los vinos según su promedio de reseñas premium"""
        # TODO)) Tomo _promediosSommelier de dentro de cada vino 
        iterador = VinoIterator(self._vinos)
        self.iterador.Primero()
        vinosOrdenados = []
        while not iterador.HaTerminado():
            vino = iterador.Actual()
            if vino.tieneReseñasPremiumEnPeriodo(self._fechaDesde, self._fechaHasta):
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
            iterador.Siguiente()
        return vinosOrdenados


    def getPaisBodega(self, región):
        """TODO)) Devuelve el país en el que se encuentra una bodega"""
        for pais in self._paises:
            if pais.esTuRegión(región):
                return pais.nombre
        return None

