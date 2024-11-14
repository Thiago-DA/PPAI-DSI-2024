from abc import ABC, abstractmethod

class Iiterador(ABC):
    @classmethod
    def __subclasshook__(cls, subclass):
        return (
            hasattr(subclass, 'Primero') and
            callable(subclass.primero) and
            hasattr(subclass, 'Siguiente') and
            callable(subclass.siguiente) and
            hasattr(subclass, 'HaTerminado') and
            callable(subclass.haterminado) and
            hasattr(subclass, 'Actual') and
            callable(subclass.actual) and
            hasattr(subclass, '__cumpleFiltro') and
            callable(subclass.__cumpleFiltro)
        )

    @abstractmethod

    @abstractmethod
    def primero(self):
        raise NotImplementedError
    @abstractmethod
    def siguiente(self):
        raise NotImplementedError
    @abstractmethod    
    def haTerminado(self) -> bool:
        raise NotImplementedError
    @abstractmethod
    def actual(self) -> object|None:
        raise NotImplementedError
    @abstractmethod
    def _cumpleFiltro(self, filtros:object) -> bool:
        raise NotImplementedError
