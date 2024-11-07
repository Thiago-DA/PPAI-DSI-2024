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
        pass
    @abstractmethod
    def siguiente(self):
        pass
    @abstractmethod    
    def haTerminado(self) -> bool:
        pass
    @abstractmethod
    def actual(self) -> object:
        pass
    
