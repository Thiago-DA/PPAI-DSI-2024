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
    def Primero(self):
        pass
    @abstractmethod
    def Siguiente(self):
        pass
    @abstractmethod    
    def HaTerminado(self) -> bool:
        pass
    @abstractmethod
    def Actual(self) -> object:
        pass
    
