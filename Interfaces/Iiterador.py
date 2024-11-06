from abc import ABC, abstractmethod

class Iiterator(ABC):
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
