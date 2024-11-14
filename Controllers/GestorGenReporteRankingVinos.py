from datetime import date
from Interfaces.Impresora import ImpresoraReportes
from Interfaces.Iiterable import Iiterable
from Interfaces.Iiterador import Iiterador
from Models.Vino import Vino
from Models.VinoIterator import VinoIterator
from Data.Desmaterializador import Desmaterializador


class GestorGenReporteRankingVinos(Iiterable):

    """Gestor encargado de controlar y coordinar
    la lógica del negocio para generar un Excel
    con el ranking de los vinos"""

    def __init__(self):
        self._fechaDesde = date(1970, 1, 1)
        self._fechaHasta  = date(1970, 1, 1)
        self._tiposReseña = []
        self._paises = []
        self._vinos = []
        self._tipoReseñaSel = ""
        self._DB = Desmaterializador()
        self._impresoraReporte = None
        

    @property
    def promediosSommelier(self) -> list:
        return self._promediosSommelier

    @promediosSommelier.setter
    def promediosSommelier(self, value: list):
        self._promediosSommelier = value


    def getTiposReseñaDB(self):
        self._tiposReseña = self._DB.desMaterializarTiposReseña()


    def getPaisesDB(self):
        self._paises = self._DB.desMaterializarPaises()


    def getVinosDB(self):
        self._vinos = self._DB.desMaterializarVinos()


    def cargarDatosEnMemoria(self):
        self.getVinosDB()
        self.getPaisesDB()
        self.getTiposReseñaDB()


    def generarRankingVinos(self, pantalla):
        """Método que inicia la lógica de negocio"""
        self.cargarDatosEnMemoria()
        self._pantalla = pantalla
        self._pantalla.solicitarFechaDesdeYHasta()


    def tomarConfirmaciónGenReporte(self):
        try:
            vinosConReseñaPremium = self.buscarVinosYPromediar(self._tipoReseñaSel)
            if vinosConReseñaPremium is not None:
                vinosOrdenados = self.ordenarPorCalificaciónPremium(vinosConReseñaPremium)
                self.generarReporte(vinosOrdenados)
        except LookupError:
            self._pantalla.informarNoSePudoGenerarReporte("No fue posible generar un reporte.\n"\
                "Puede que no hayan reseñas suficientes,\no que el tipo seleccionado no esté implementado.")
            return
        except NotImplementedError:
            print("Alguna macana se mandó el programador.")
        except Exception as e:
            print(e)


    def buscarVinosYPromediar(self, tipo):
        iterador = self.crearIterador(self._vinos, [self._fechaDesde, self._fechaHasta])
        if iterador is None or not isinstance(iterador, VinoIterator):
            raise NotImplementedError
        iterador.primero()
        vinosFiltrados = []
        while not iterador.haTerminado():
            if tipo == "De Sommelier":
                try:
                    vinoFiltradoConPromedio = iterador.actual()
                    if vinoFiltradoConPromedio is not None:
                        vinosFiltrados.append(vinoFiltradoConPromedio)
                except Exception as e:
                    print("Error en buscarVinosYPromediar: ", e)
                    raise LookupError
            elif tipo == "Normales":
                raise LookupError
            elif tipo == "De Amigos":
                raise LookupError
            iterador.siguiente()
        if len(vinosFiltrados) > 0:
            return vinosFiltrados
        return None


    def ordenarPorCalificaciónPremium(self, vinosConReseñaPremium):
        iterador = self.crearIterador(vinosConReseñaPremium)
        # Fail early if needed
        if iterador is None or not isinstance(iterador, VinoIterator):
            return
        iterador.primero()
        vPromOrdenados = []
        while not iterador.haTerminado():
            vino = iterador.actual()
            if vino is not None:
                try:
                    vPromOrdenados = self.ordenarVinosMayorAMenor(vino, vPromOrdenados)
                except Exception as e:
                    print("Probablemente se pasaron vinos sin reseñas premium a la función. Error: ", e)
                    raise LookupError
            iterador.siguiente()
        return vPromOrdenados


    def tomarFechaDesdeYHasta(self, fechaDesde:date, fechaHasta:date):
        self._fechaDesde = fechaDesde
        self._fechaHasta = fechaHasta
        return self.validarFechas()


    def validarFechas(self):
        # Si las fechas son iguales entonces se toman todas las de un solo día
        sonValidas = self._fechaDesde <= self._fechaHasta
        self._pantalla.solicitarTipoReseña(sonValidas, self._tiposReseña)
        return sonValidas


    def tomarTipoReseña(self, tipo:str|None):
        self._tipoReseñaSel = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self._pantalla.mostrarYSolicitarTiposReporte(habilitado)


    def tomarTipoReporte(self, tipo:ImpresoraReportes|None):
        self._impresoraReporte = tipo
        habilitado = True
        if tipo is None:
            habilitado = False
        self._pantalla.solicitarConfirmaciónGenReporte(habilitado)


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
                    paisesBodegas.append(self.getPaisRegión(region))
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


    def crearIterador(self, elementos, filtros:list=[]) -> Iiterador|None:
        if all(isinstance(e, Vino) for e in elementos):
            return VinoIterator(elementos, filtros)
        # elif all(isinstance(e, Reseña) for e in elementos):
        #     return ReseñaIterator
        # elif all(isinstance(e, Pais) for e in elementos):
        #     return PaisIterator 
        return None
    

    def ordenarVinosMayorAMenor(self, vino, listaParaInsertarVinoEnOrden, atributoAOrdenar="premium"):
        listaOrdenada = listaParaInsertarVinoEnOrden[:]
        if len(listaOrdenada) > 0:
            for index, vinoOrd in enumerate(listaOrdenada):
                # Posible strategy
                if atributoAOrdenar == "premium":
                    if vino.promedioPremium >= vinoOrd.promedioPremium:
                        listaOrdenada.insert(index, vino)
                        break
                    elif index + 1 == len(listaOrdenada):
                        listaOrdenada.append(vino)
                elif atributoAOrdenar == "precio":
                    # lógica ordenamiento por precio
                    pass
        else:
            listaOrdenada.append(vino)
        return listaOrdenada


    def getPaisRegión(self, región):
        for pais in self._paises:
            if pais.esTuRegión(región):
                return pais.nombre
        return None

