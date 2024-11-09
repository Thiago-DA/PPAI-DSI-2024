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
            callable(subclass.actual)
        )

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
    def actual(self, filtros:object) -> object|None:
        raise NotImplementedError
    @abstractmethod
    def cumpleFiltro(self, filtros:object) -> bool:
        raise NotImplementedError
