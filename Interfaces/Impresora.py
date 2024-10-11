import abc

class ImpresoraReportes(metaclass=abc.ABCMeta):
    """Interfaz para generar reportes"""
    @classmethod
    def __subclasshook__(cls, subclass):
        return (hasattr(subclass, 'crearReporte') and 
            callable(subclass.load_data_source))

    @abc.abstractmethod
    def crearReporte(self, datosReporte: list) -> list:
        pass
