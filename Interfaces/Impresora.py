from abc import ABC, ABCMeta, abstractmethod

class ImpresoraReportes(ABC, metaclass=ABCMeta):
    """Interfaz para generar reportes"""
    @classmethod
    def __subclasshook__(cls, subclass):
        return (hasattr(subclass, 'crearReporteVinos') and 
            callable(subclass.crearReporteVinos))

    @abstractmethod
    def crearReporteVinos(self, datosReporte) -> list:
        raise NotImplementedError
