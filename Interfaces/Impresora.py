import abc
from datetime import date

class ImpresoraReportes(metaclass=abc.ABCMeta):
    """Interfaz para generar reportes"""
    @classmethod
    def __subclasshook__(cls, subclass):
        return (hasattr(subclass, 'crearReporteVinos') and 
            callable(subclass.load_data_source))

    @abc.abstractmethod
    def crearReporteVinos(self, datosReporte) -> list:
        pass
