from abc import ABC, abstractmethod
from Interfaces import Iiterador

class Iiterable(ABC):
    @abstractmethod
    def creariterador(elementos:[]) -> Iiterador:
        """Devuelve un iterador para la colección."""
        pass

